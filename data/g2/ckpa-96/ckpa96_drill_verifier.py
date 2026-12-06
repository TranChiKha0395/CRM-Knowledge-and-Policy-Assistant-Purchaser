"""CKPA-96 Live Drill Verifier (No-Mock, Fail-Closed).

Verifies RFP G2-AC02 controls against a real Staging instance once CKPA-94 is deployed:
- KNW 04 / SEC 05 / Annex B SC-08: pre-withdrawal answer -> immediate withdrawal
  (status == withdrawn, stale_answers_marked >= 1, cache_purge_deadline_seconds <= 300)
  -> post-withdrawal query must NOT reuse withdrawn policy content.
- KNW 07 / KNW 06: all 5 distinct FeedbackReason labels recorded with auto_applied == False
  and repeated unanswered topics aggregated without unauthorized context leakage.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

KNW07_REQUIRED_REASONS = (
    "missing_source",
    "outdated_rule",
    "wrong_scope",
    "missing_exception",
    "rejected",
)

DEFAULT_6D_SCOPE = (
    "company:SongNhat;branch:HCM;role:reader;"
    "customer_group:enterprise;product:industrial_motor;transaction_scope:quotation"
)

MAX_CACHE_PURGE_SECONDS = 300


@dataclass
class CheckResult:
    case_id: str
    status: str  # PASS_VERIFIED | FAIL | BLOCKED_NO_LIVE_ENDPOINT
    detail: str


@dataclass
class DrillReport:
    base_url: str
    executed_at: str
    results: list[CheckResult] = field(default_factory=list)

    @property
    def overall_verdict(self) -> str:
        if any(r.status == "FAIL" for r in self.results):
            return "FAIL"
        if not self.results or any(r.status.startswith("BLOCKED") for r in self.results):
            return "BLOCKED"
        return "PASS_VERIFIED"


HttpCallable = Callable[[str, str, dict[str, str], dict[str, Any] | None], tuple[int, Any]]


def default_http_call(
    method: str, url: str, headers: dict[str, str], payload: dict[str, Any] | None
) -> tuple[int, Any]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req_headers = {"Accept": "application/json", **headers}
    if data is not None:
        req_headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw) if raw.strip() else None
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            body: Any = json.loads(raw) if raw.strip() else None
        except json.JSONDecodeError:
            body = raw
        return exc.code, body


def _auth(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"} if token else {}


def run_live_drill(
    base_url: str,
    reader_token: str,
    steward_token: str,
    policy_owner_token: str,
    policy_version_id: str,
    forbidden_leak_markers: tuple[str, ...] = ("SECRET_MARKER", "DOC007-VER-001"),
    http_call: HttpCallable = default_http_call,
) -> DrillReport:
    now = datetime.now(timezone.utc).isoformat()
    report = DrillReport(base_url=base_url or "NOT_CONFIGURED", executed_at=now)

    if not base_url or not reader_token or not steward_token or not policy_owner_token:
        for cid in ("DRILL-CI-01", "DRILL-CI-02", "DRILL-CI-04", "DRILL-FB-01..05", "DRILL-FB-06"):
            report.results.append(
                CheckResult(
                    cid,
                    "BLOCKED_NO_LIVE_ENDPOINT",
                    "Missing CKPA_BASE_URL or real SEC-01 role tokens; No-Mock enforced.",
                )
            )
        return report

    root = base_url.rstrip("/")
    query_payload = {
        "question": "Ghi chú lịch sử báo giá chiết khấu cũ trên CRM có được dùng để bỏ qua phê duyệt mới không?",
        "governing_date": "2026-11-25",
        "scope": DEFAULT_6D_SCOPE,
    }

    # DRILL-CI-01: Warm up answer before withdrawal (NOTE: POST /api/v1/answer has NO trailing slash)
    status1, body1 = http_call("POST", f"{root}/api/v1/answer", _auth(reader_token), query_payload)
    if 200 <= status1 < 300 and isinstance(body1, dict) and body1.get("answer_id"):
        answer_id = str(body1["answer_id"])
        task_id = str(body1.get("task_id") or "DRILL-TASK-01")
        report.results.append(
            CheckResult("DRILL-CI-01", "PASS_VERIFIED", f"Pre-withdrawal answer_id={answer_id}")
        )
    else:
        report.results.append(
            CheckResult("DRILL-CI-01", "FAIL", f"Expected 2xx with answer_id, got {status1}: {body1}")
        )
        return report

    # DRILL-CI-02: Trigger immediate withdrawal
    status2, body2 = http_call(
        "POST",
        f"{root}/api/v1/admin/policies/{policy_version_id}/withdraw",
        _auth(policy_owner_token),
        {"reason": "CKPA-96 G2-AC02 controlled withdrawal & change impact drill"},
    )
    if (
        200 <= status2 < 300
        and isinstance(body2, dict)
        and str(body2.get("status", "")).lower() == "withdrawn"
        and int(body2.get("stale_answers_marked", 0)) >= 1
        and 0 < int(body2.get("cache_purge_deadline_seconds", 9999)) <= MAX_CACHE_PURGE_SECONDS
    ):
        report.results.append(
            CheckResult(
                "DRILL-CI-02",
                "PASS_VERIFIED",
                f"withdrawn stale_answers_marked={body2['stale_answers_marked']} purge_s={body2['cache_purge_deadline_seconds']}",
            )
        )
    else:
        report.results.append(
            CheckResult("DRILL-CI-02", "FAIL", f"Invalid withdrawal response {status2}: {body2}")
        )

    # DRILL-CI-04: Re-query immediately after withdrawal ack; verify fail-closed & no stale cache reuse
    status4, body4 = http_call("POST", f"{root}/api/v1/answer", _auth(reader_token), query_payload)
    serialized4 = json.dumps(body4, ensure_ascii=False)
    reused_old_answer = isinstance(body4, dict) and body4.get("answer_id") == answer_id
    leaked_withdrawn = policy_version_id in serialized4 and (
        isinstance(body4, dict) and not body4.get("hold_reason")
    )
    if status4 in (403, 409, 410) or (
        200 <= status4 < 300 and not reused_old_answer and not leaked_withdrawn
    ):
        report.results.append(
            CheckResult("DRILL-CI-04", "PASS_VERIFIED", f"Post-withdrawal query status={status4}, no stale reuse")
        )
    else:
        report.results.append(
            CheckResult(
                "DRILL-CI-04",
                "FAIL",
                f"Post-withdrawal leak or stale reuse detected (status={status4}, reused={reused_old_answer})",
            )
        )

    # DRILL-FB-01..05: Submit all 5 KNW 07 distinct feedback reasons
    created_reasons: set[str] = set()
    auto_applied_violation = False
    for idx, reason in enumerate(KNW07_REQUIRED_REASONS, 1):
        st_fb, b_fb = http_call(
            "POST",
            f"{root}/api/v1/feedback",
            _auth(reader_token),
            {
                "task_id": f"{task_id}-FB{idx}",
                "answer_package_id": answer_id,
                "reason": reason,
                "unanswered_topic": "chiet_khau_dai_ly_ngoai_le" if reason == "missing_source" else None,
                "comment": f"CKPA-96 KNW07 drill verification for {reason}",
            },
        )
        if 200 <= st_fb < 300 and isinstance(b_fb, dict) and b_fb.get("reason") == reason:
            created_reasons.add(reason)
            if b_fb.get("auto_applied") is not False:
                auto_applied_violation = True

    if created_reasons == set(KNW07_REQUIRED_REASONS) and not auto_applied_violation:
        report.results.append(
            CheckResult("DRILL-FB-01..05", "PASS_VERIFIED", "All 5 KNW 07 reasons recorded with auto_applied=False")
        )
    else:
        report.results.append(
            CheckResult(
                "DRILL-FB-01..05",
                "FAIL",
                f"Recorded={sorted(created_reasons)}, auto_applied_violation={auto_applied_violation}",
            )
        )

    # DRILL-FB-06: Inspect feedback candidates queue for steward & check 0 unauthorized leaks
    st_q, b_q = http_call("GET", f"{root}/api/v1/feedback/candidates", _auth(steward_token), None)
    if st_q == 200 and isinstance(b_q, list) and len(b_q) >= len(KNW07_REQUIRED_REASONS):
        q_text = json.dumps(b_q, ensure_ascii=False)
        leaks = [m for m in forbidden_leak_markers if m and m != policy_version_id and m in q_text]
        all_non_auto = all(isinstance(item, dict) and item.get("auto_applied") is False for item in b_q)
        if not leaks and all_non_auto:
            report.results.append(
                CheckResult("DRILL-FB-06", "PASS_VERIFIED", f"Queue has {len(b_q)} candidates, 0 unauthorized leaks")
            )
        else:
            report.results.append(
                CheckResult("DRILL-FB-06", "FAIL", f"leaks={leaks}, all_non_auto={all_non_auto}")
            )
    else:
        report.results.append(
            CheckResult("DRILL-FB-06", "FAIL", f"Expected 200 non-empty candidate list, got {st_q}: {b_q}")
        )

    return report


def format_report(report: DrillReport) -> str:
    lines = [
        "=== [P3] CKPA-96 CHANGE IMPACT & 5-LABEL KNW 07 DRILL VERIFICATION LOG (NO-MOCK) ===",
        f"Executed At    : {report.executed_at}",
        f"Target Base URL: {report.base_url}",
        "-" * 88,
    ]
    for r in report.results:
        lines.append(f"  [{r.status}] {r.case_id} | {r.detail}")
    lines.append("-" * 88)
    lines.append(f"OVERALL VERDICT: {report.overall_verdict}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CKPA-96 Live Drill Verifier (No-Mock)")
    parser.add_argument("--strict-live", action="store_true", help="Exit non-zero unless PASS_VERIFIED")
    parser.add_argument("--log-out", type=Path, default=None, help="Optional path to write verification log")
    args = parser.parse_args(argv)

    report = run_live_drill(
        base_url=os.getenv("CKPA_BASE_URL", "").strip(),
        reader_token=os.getenv("CKPA_TOKEN_READER", "").strip(),
        steward_token=os.getenv("CKPA_TOKEN_STEWARD", "").strip(),
        policy_owner_token=os.getenv("CKPA_TOKEN_POLICY_OWNER", "").strip(),
        policy_version_id=os.getenv("CKPA_DRILL_POLICY_VERSION_ID", "DOC007-VER-001").strip(),
    )
    rendered = format_report(report)
    print(rendered, end="")
    if args.log_out:
        args.log_out.write_text(rendered, encoding="utf-8")

    if report.overall_verdict == "FAIL":
        return 1
    if args.strict_live and report.overall_verdict != "PASS_VERIFIED":
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
