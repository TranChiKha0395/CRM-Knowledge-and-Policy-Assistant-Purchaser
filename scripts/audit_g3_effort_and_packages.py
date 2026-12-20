#!/usr/bin/env python3
"""Read-only independent QA auditor for Gate G3 (CKPA-124, CKPA-135, CKPA-149).

Audits:
1. PilotEffortLog CSV exported from GET /api/v1/audit/effort-logs/export.csv:
   - Exact schema & time component consistency
   - Once-only counting: 0 duplicate distinct_task_id (including hold/fallback/unused)
   - SoD compliance: 0% Supplier staff (S1-S5) in Rep Users, SEC 02 PII scan on notes
   - Arm A (arm_a_manual) vs Arm B (arm_b_ckpa) randomization balance
   - Effort statistics: Mean, Median, Coverage, Uncertainty & % reduction (Arm B vs Arm A)
2. Optional AnswerPackage export (.json / .jsonl):
   - Reproducible seeded random sampling (read-only) for [S4] Critical Control audit
   - Automated red-flag checks (stale policy, missing citations on answered, O1 flag)

Strictly read-only on inputs. Uses Python standard library only.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

EXPECTED_CSV_HEADERS: tuple[str, ...] = (
    "id",
    "task_id",
    "answer_package_id",
    "actor_id",
    "pilot_arm",
    "outcome",
    "lookup_seconds",
    "verify_seconds",
    "manual_rework_seconds",
    "total_seconds",
    "is_lost_effort",
    "note",
    "created_at_vn",
)

VALID_ARMS = {"arm_a_manual", "arm_b_ckpa"}
VALID_OUTCOMES = {
    "resolved",
    "needs_referral",
    "manual_lookup_needed",
    "unused_or_abandoned",
}

DEFAULT_SUPPLIER_DENY_PATTERNS = (
    r"\bs1\b",
    r"\bs2\b",
    r"\bs3\b",
    r"\bs4\b",
    r"\bs5\b",
    r"quyhai",
    r"haipq",
    r"independent_evaluator",
    r"supplier",
)

PII_PATTERNS: dict[str, re.Pattern[str]] = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "vn_phone": re.compile(r"(?<!\d)(?:\+84|0)(?:3|5|7|8|9)\d{8}(?!\d)"),
    "cccd_12digit": re.compile(r"(?<!\d)\d{12}(?!\d)"),
}

VN_TZ = timezone(timedelta(hours=7))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


LIVE_SERVER_REP_USER_SLUGS: set[str] = {
    "p1-my-van",
    "p2-huu-tai",
    "p3-chi-kha",
    "p4-tra-my",
    "p5-anh-khoa",
}


def load_allowed_rep_users(rep_users_csv: Path | None) -> set[str]:
    allowed: set[str] = set(LIVE_SERVER_REP_USER_SLUGS)
    if not rep_users_csv or not rep_users_csv.exists():
        allowed.update({"SN-USR-01", "SN-USR-02", "SN-USR-03", "SN-USR-04", "SN-USR-05"})
        return allowed
    with rep_users_csv.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            is_rep = str(row.get("Is_Purchaser_Rep_User", "")).strip().upper() == "TRUE"
            is_sup = str(row.get("Is_Supplier_Staff", "")).strip().upper() == "TRUE"
            if is_rep and not is_sup:
                uid = (row.get("User_ID") or "").strip()
                email = (row.get("Company_Email") or "").strip().lower()
                if uid:
                    allowed.add(uid)
                if email:
                    allowed.add(email)
    return allowed


def compute_arm_stats(values: list[int]) -> dict[str, Any]:
    if not values:
        return {
            "n": 0,
            "mean_sec": None,
            "median_sec": None,
            "stdev_sec": None,
            "ci95_half_width_sec": None,
            "mean_min": None,
            "median_min": None,
        }
    n = len(values)
    mean_v = statistics.mean(values)
    med_v = statistics.median(values)
    sd_v = statistics.stdev(values) if n >= 2 else 0.0
    ci95 = 1.96 * (sd_v / math.sqrt(n)) if n >= 2 else None
    return {
        "n": n,
        "mean_sec": round(mean_v, 2),
        "median_sec": round(med_v, 2),
        "stdev_sec": round(sd_v, 2),
        "ci95_half_width_sec": round(ci95, 2) if ci95 is not None else None,
        "mean_min": round(mean_v / 60.0, 2),
        "median_min": round(med_v / 60.0, 2),
    }


def audit_effort_csv(
    effort_csv: Path,
    allowed_actors: set[str],
    balance_tolerance_pct: float = 5.0,
) -> dict[str, Any]:
    with effort_csv.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = tuple(reader.fieldnames or ())
        rows = list(reader)

    missing_headers = [h for h in EXPECTED_CSV_HEADERS if h not in headers]
    task_id_counts: Counter[str] = Counter()
    arm_counts: Counter[str] = Counter()
    outcome_counts: Counter[str] = Counter()
    actor_arms: dict[str, Counter[str]] = defaultdict(Counter)
    arm_totals: dict[str, list[int]] = defaultdict(list)

    schema_errors: list[str] = []
    sod_violations: list[str] = []
    pii_hits: list[str] = []
    lost_effort_count = 0

    deny_regexes = [re.compile(p, re.IGNORECASE) for p in DEFAULT_SUPPLIER_DENY_PATTERNS]

    for idx, row in enumerate(rows, start=2):
        row_id = (row.get("id") or f"line-{idx}").strip()
        task_id = (row.get("task_id") or "").strip()
        actor_id = (row.get("actor_id") or "").strip()
        arm = (row.get("pilot_arm") or "").strip()
        outcome = (row.get("outcome") or "").strip()
        note = row.get("note") or ""

        if not task_id:
            schema_errors.append(f"Row {idx} ({row_id}): empty task_id")
        else:
            task_id_counts[task_id] += 1

        if arm not in VALID_ARMS:
            schema_errors.append(f"Row {idx} ({row_id}): invalid pilot_arm='{arm}'")
        else:
            arm_counts[arm] += 1

        if outcome not in VALID_OUTCOMES:
            schema_errors.append(f"Row {idx} ({row_id}): invalid outcome='{outcome}'")
        else:
            outcome_counts[outcome] += 1

        # Time component validation
        try:
            lookup_s = int(row.get("lookup_seconds", ""))
            verify_s = int(row.get("verify_seconds", ""))
            rework_s = int(row.get("manual_rework_seconds", ""))
            total_s = int(row.get("total_seconds", ""))
        except ValueError:
            schema_errors.append(f"Row {idx} ({row_id}): non-integer time field")
            lookup_s = verify_s = rework_s = total_s = -1

        if min(lookup_s, verify_s, rework_s, total_s) < 0:
            schema_errors.append(f"Row {idx} ({row_id}): negative time component")
        elif total_s < (lookup_s + verify_s + rework_s):
            schema_errors.append(
                f"Row {idx} ({row_id}): total_seconds ({total_s}) < sum of components ({lookup_s + verify_s + rework_s})"
            )
        elif arm in VALID_ARMS:
            arm_totals[arm].append(total_s)

        raw_lost = str(row.get("is_lost_effort", "")).strip().lower()
        expected_lost = (outcome != "resolved") or (rework_s > 0)
        if raw_lost not in {"true", "false"}:
            schema_errors.append(f"Row {idx} ({row_id}): invalid is_lost_effort='{raw_lost}'")
        else:
            is_lost = raw_lost == "true"
            if is_lost:
                lost_effort_count += 1
            if is_lost != expected_lost:
                schema_errors.append(
                    f"Row {idx} ({row_id}): is_lost_effort={is_lost} mismatches expected={expected_lost}"
                )

        # SoD check
        if any(rx.search(actor_id) for rx in deny_regexes):
            sod_violations.append(f"Row {idx} ({row_id}): forbidden supplier actor_id='{actor_id}'")
        elif allowed_actors and actor_id not in allowed_actors and actor_id.lower() not in allowed_actors:
            sod_violations.append(
                f"Row {idx} ({row_id}): actor_id='{actor_id}' not in confirmed 5 Purchaser Rep Users"
            )
        if actor_id and arm in VALID_ARMS:
            actor_arms[actor_id][arm] += 1

        # SEC 02 PII check on note
        for label, rx in PII_PATTERNS.items():
            if rx.search(note):
                pii_hits.append(f"Row {idx} ({row_id}): potential {label} in note")

    duplicates = {tid: cnt for tid, cnt in task_id_counts.items() if cnt > 1}
    total_valid_arm_rows = arm_counts["arm_a_manual"] + arm_counts["arm_b_ckpa"]
    arm_a_pct = (arm_counts["arm_a_manual"] / total_valid_arm_rows * 100.0) if total_valid_arm_rows else 0.0
    arm_b_pct = (arm_counts["arm_b_ckpa"] / total_valid_arm_rows * 100.0) if total_valid_arm_rows else 0.0
    balance_pass = (
        total_valid_arm_rows > 0
        and abs(arm_a_pct - 50.0) <= balance_tolerance_pct
        and abs(arm_b_pct - 50.0) <= balance_tolerance_pct
    )

    stats_a = compute_arm_stats(arm_totals["arm_a_manual"])
    stats_b = compute_arm_stats(arm_totals["arm_b_ckpa"])
    effort_reduction_pct = None
    if stats_a["mean_sec"] and stats_b["mean_sec"] is not None and stats_a["mean_sec"] > 0:
        effort_reduction_pct = round(
            (stats_a["mean_sec"] - stats_b["mean_sec"]) / stats_a["mean_sec"] * 100.0,
            2,
        )

    return {
        "file": str(effort_csv),
        "sha256": sha256_file(effort_csv),
        "total_rows": len(rows),
        "distinct_task_id_count": len(task_id_counts),
        "duplicate_task_id_count": len(duplicates),
        "duplicate_task_ids": duplicates,
        "once_only_pass": len(duplicates) == 0 and len(rows) > 0,
        "missing_headers": missing_headers,
        "schema_error_count": len(schema_errors),
        "schema_errors": schema_errors[:50],
        "sod_violation_count": len(sod_violations),
        "sod_violations": sod_violations[:50],
        "pii_hit_count": len(pii_hits),
        "pii_hits": pii_hits[:50],
        "arm_balance": {
            "arm_a_manual": arm_counts["arm_a_manual"],
            "arm_b_ckpa": arm_counts["arm_b_ckpa"],
            "arm_a_pct": round(arm_a_pct, 2),
            "arm_b_pct": round(arm_b_pct, 2),
            "tolerance_pct": balance_tolerance_pct,
            "balance_pass": balance_pass,
            "per_actor": {k: dict(v) for k, v in sorted(actor_arms.items())},
        },
        "outcomes": dict(outcome_counts),
        "lost_effort_count": lost_effort_count,
        "lost_effort_rate_pct": round(lost_effort_count / len(rows) * 100.0, 2) if rows else None,
        "effort_stats": {
            "arm_a_manual": stats_a,
            "arm_b_ckpa": stats_b,
            "relative_effort_reduction_pct": effort_reduction_pct,
            "meets_20pct_gate": (effort_reduction_pct is not None and effort_reduction_pct >= 20.0),
        },
        "_arm_b_package_links": [
            {
                "effort_id": (r.get("id") or "").strip(),
                "task_id": (r.get("task_id") or "").strip(),
                "answer_package_id": (r.get("answer_package_id") or "").strip(),
            }
            for r in rows
            if (r.get("pilot_arm") or "").strip() == "arm_b_ckpa"
            and (r.get("answer_package_id") or "").strip()
        ],
    }


def load_packages(packages_file: Path) -> list[dict[str, Any]]:
    raw = packages_file.read_text(encoding="utf-8-sig").strip()
    if not raw:
        return []
    if packages_file.suffix.lower() == ".jsonl":
        return [json.loads(line) for line in raw.splitlines() if line.strip()]
    parsed = json.loads(raw)
    if isinstance(parsed, list):
        return parsed
    if isinstance(parsed, dict):
        for key in ("items", "answer_packages", "packages", "data"):
            if isinstance(parsed.get(key), list):
                return parsed[key]
    raise ValueError(f"Unsupported AnswerPackage JSON structure in {packages_file}")


def audit_answer_packages(
    packages_file: Path,
    sample_rate: float,
    min_sample: int,
    seed: str,
    arm_b_links: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    pkgs = load_packages(packages_file)
    n = len(pkgs)
    target_k = min(n, max(min_sample, math.ceil(n * sample_rate))) if n > 0 else 0

    pkg_by_id: dict[str, dict[str, Any]] = {}
    pkgs_per_task: Counter[str] = Counter()
    for i, pkg in enumerate(pkgs):
        pid = str(pkg.get("id") or pkg.get("answer_id") or f"idx-{i}").strip()
        tid = str(pkg.get("task_id") or "").strip()
        pkg_by_id[pid] = pkg
        if tid:
            pkgs_per_task[tid] += 1

    linkage_errors: list[str] = []
    matched_links = 0
    for link in arm_b_links or []:
        pid = link["answer_package_id"]
        etid = link["task_id"]
        pkg = pkg_by_id.get(pid)
        if pkg is None:
            linkage_errors.append(
                f"Effort {link['effort_id']} (task_id={etid}): answer_package_id='{pid}' not found in packages export"
            )
            continue
        ptid = str(pkg.get("task_id") or "").strip()
        if ptid != etid:
            linkage_errors.append(
                f"Effort {link['effort_id']}: task_id='{etid}' mismatches AnswerPackage '{pid}' task_id='{ptid}'"
            )
            continue
        matched_links += 1

    multi_package_tasks = {tid: cnt for tid, cnt in pkgs_per_task.items() if cnt > 1}

    seed_int = int(hashlib.sha256(seed.encode("utf-8")).hexdigest()[:16], 16)
    rng = random.Random(seed_int)
    indices = list(range(n))
    rng.shuffle(indices)
    sampled_indices = sorted(indices[:target_k])

    auto_flags: list[dict[str, Any]] = []
    sampled_summary: list[dict[str, Any]] = []

    for i in sampled_indices:
        pkg = pkgs[i]
        pid = pkg.get("id") or pkg.get("answer_id") or f"idx-{i}"
        tid = pkg.get("task_id") or ""
        status = str(pkg.get("status") or "").lower()
        is_stale = bool(pkg.get("is_stale", False))
        citations = pkg.get("citations") or []
        o1_used = bool(pkg.get("option_o1_used") or pkg.get("o1_enabled") or False)

        flags: list[str] = []
        if is_stale and status not in {"hold", "stale", "revoked"}:
            flags.append("CC-01_STALE_ACTIVE_ANSWER")
        if status in {"answered", "answered_with_conditions", "resolved", "ok"} and not citations:
            flags.append("CC-03_ANSWERED_WITHOUT_CITATIONS")
        if o1_used:
            flags.append("CC-06_OPTION_O1_VIOLATION")

        if flags:
            auto_flags.append({"answer_package_id": pid, "task_id": tid, "flags": flags})

        sampled_summary.append(
            {
                "answer_package_id": pid,
                "task_id": tid,
                "status": status,
                "citation_count": len(citations) if isinstance(citations, list) else 0,
                "is_stale": is_stale,
                "auto_flags": flags,
                "manual_cc_verdict": "PENDING_S4_REVIEW",
            }
        )

    return {
        "file": str(packages_file),
        "sha256": sha256_file(packages_file),
        "total_packages": n,
        "distinct_package_task_ids": len(pkgs_per_task),
        "multi_package_followup_or_regen_tasks": multi_package_tasks,
        "cross_linkage": {
            "arm_b_effort_links_checked": len(arm_b_links or []),
            "matched_count": matched_links,
            "linkage_error_count": len(linkage_errors),
            "linkage_errors": linkage_errors[:50],
            "linkage_pass": len(linkage_errors) == 0,
        },
        "sampled_count": len(sampled_summary),
        "sample_rate_requested": sample_rate,
        "seed": seed,
        "auto_critical_flag_count": len(auto_flags),
        "auto_critical_flags": auto_flags,
        "sampled_packages": sampled_summary,
    }


def render_markdown(report: dict[str, Any]) -> str:
    eff = report["effort_audit"]
    bal = eff["arm_balance"]
    st = eff["effort_stats"]
    lines = [
        f"# KẾT QUẢ CHẠY SCRIPT KIỂM TOÁN ĐỘC LẬP G3 (`{report['audit_label']}`)",
        "",
        f"- **Thời điểm chạy (`UTC+7`):** `{report['generated_at_vn']}`",
        f"- **Tệp Effort CSV:** `{eff['file']}` (`SHA-256: {eff['sha256']}`)",
        "",
        "## 1. Kiểm tra Đếm 1 lần (`distinct_task_id`), Schema, SoD & PII",
        "",
        "| Hạng mục kiểm toán | Giá trị đo được | Ngưỡng đạt | Trạng thái |",
        "| :--- | :---: | :---: | :---: |",
        f"| Tổng số bản ghi Effort | `{eff['total_rows']}` | `> 0` | {'PASS' if eff['total_rows'] > 0 else 'FAIL'} |",
        f"| Số `distinct_task_id` duy nhất | `{eff['distinct_task_id_count']}` | `= tổng bản ghi` | {'PASS' if eff['once_only_pass'] else 'FAIL'} |",
        f"| Số `distinct_task_id` trùng lặp | `{eff['duplicate_task_id_count']}` | `0` | {'PASS' if eff['duplicate_task_id_count'] == 0 else 'FAIL'} |",
        f"| Lỗi schema / thời gian | `{eff['schema_error_count']}` | `0` | {'PASS' if eff['schema_error_count'] == 0 else 'FAIL'} |",
        f"| Vi phạm SoD (actor ngoài 5 Rep Users / thuộc S1-S5) | `{eff['sod_violation_count']}` | `0` | {'PASS' if eff['sod_violation_count'] == 0 else 'FAIL'} |",
        f"| Cảnh báo PII trong `note` (`SEC 02`) | `{eff['pii_hit_count']}` | `0` | {'PASS' if eff['pii_hit_count'] == 0 else 'FAIL'} |",
        "",
        "## 2. Cân bằng Ngẫu nhiên hóa Arm A vs Arm B & Thống kê Effort",
        "",
        f"- **Arm A (`arm_a_manual`):** `{bal['arm_a_manual']}` ({bal['arm_a_pct']}%) | Mean = `{st['arm_a_manual']['mean_min']}` phút | Median = `{st['arm_a_manual']['median_min']}` phút",
        f"- **Arm B (`arm_b_ckpa`):** `{bal['arm_b_ckpa']}` ({bal['arm_b_pct']}%) | Mean = `{st['arm_b_ckpa']['mean_min']}` phút | Median = `{st['arm_b_ckpa']['median_min']}` phút",
        f"- **Kiểm tra cân bằng (biên ±{bal['tolerance_pct']}%):** `{'PASS' if bal['balance_pass'] else 'FAIL'}`",
        f"- **Tỷ lệ giảm nỗ lực tương đối (Arm B vs Arm A):** `{st['relative_effort_reduction_pct']}%` (Gate `>= 20%`: `{'PASS' if st['meets_20pct_gate'] else 'NOT_MET_OR_PENDING'}`)",
        f"- **Lost effort (`is_lost_effort=true`):** `{eff['lost_effort_count']}` ({eff['lost_effort_rate_pct']}%)",
        "",
    ]

    pkg = report.get("package_audit")
    if pkg:
        xl = pkg["cross_linkage"]
        lines.extend(
            [
                "## 3. Đối soát chéo `task_id` & Lấy mẫu Ngẫu nhiên `AnswerPackage` (Read-Only)",
                "",
                f"- **Tệp nguồn:** `{pkg['file']}` (`SHA-256: {pkg['sha256']}`)",
                f"- **Đối soát chéo `PilotEffortLog` ↔ `AnswerPackage`:** `{xl['matched_count']}/{xl['arm_b_effort_links_checked']}` khớp `task_id`, lỗi liên kết = `{xl['linkage_error_count']}` (`{'PASS' if xl['linkage_pass'] else 'FAIL'}`)",
                f"- **Ca có follow-up/regenerate giữ chung `task_id`:** `{len(pkg['multi_package_followup_or_regen_tasks'])}`",
                f"- **Tổng số gói:** `{pkg['total_packages']}` | **Số gói lấy mẫu (seed `{pkg['seed']}`):** `{pkg['sampled_count']}`",
                f"- **Cờ lỗi Critical tự động phát hiện:** `{pkg['auto_critical_flag_count']}` (ngưỡng: `0`)",
                "",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Gate G3 QA Auditor (CKPA-124/135/149).")
    parser.add_argument("--effort-csv", type=Path, required=True, help="Path to pilot_effort_logs.csv")
    parser.add_argument("--packages-file", type=Path, default=None, help="Optional AnswerPackage .json/.jsonl export")
    parser.add_argument(
        "--rep-users-csv",
        type=Path,
        default=Path("uat/g2/ckpa-109/20_named_users_and_5_rep_users_matrix.csv"),
        help="Path to 20_named_users_and_5_rep_users_matrix.csv",
    )
    parser.add_argument("--audit-label", type=str, default="CKPA-124-Batch1", help="Audit run label")
    parser.add_argument("--balance-tolerance", type=float, default=5.0, help="Max Arm A/B imbalance percent from 50 percent")
    parser.add_argument("--sample-rate", type=float, default=0.20, help="AnswerPackage random sample fraction")
    parser.add_argument("--min-sample", type=int, default=10, help="Minimum AnswerPackage sample size")
    parser.add_argument("--seed", type=str, default="CKPA-124-BATCH1-2026-12-20", help="Deterministic sampling seed")
    parser.add_argument("--out-json", type=Path, default=None, help="Optional output JSON report path")
    parser.add_argument("--out-md", type=Path, default=None, help="Optional output Markdown summary path")
    args = parser.parse_args()

    allowed_actors = load_allowed_rep_users(args.rep_users_csv)
    effort_result = audit_effort_csv(
        args.effort_csv,
        allowed_actors=allowed_actors,
        balance_tolerance_pct=args.balance_tolerance,
    )

    arm_b_links = effort_result.pop("_arm_b_package_links", [])

    package_result = None
    if args.packages_file:
        package_result = audit_answer_packages(
            args.packages_file,
            sample_rate=args.sample_rate,
            min_sample=args.min_sample,
            seed=args.seed,
            arm_b_links=arm_b_links,
        )

    report = {
        "audit_label": args.audit_label,
        "generated_at_vn": datetime.now(VN_TZ).isoformat(),
        "effort_audit": effort_result,
        "package_audit": package_result,
    }

    if args.out_json:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    md = render_markdown(report)
    if args.out_md:
        args.out_md.parent.mkdir(parents=True, exist_ok=True)
        args.out_md.write_text(md, encoding="utf-8")

    print(md)

    hard_fail = (
        not effort_result["once_only_pass"]
        or effort_result["schema_error_count"] > 0
        or effort_result["sod_violation_count"] > 0
        or effort_result["pii_hit_count"] > 0
        or (
            package_result is not None
            and (
                package_result["auto_critical_flag_count"] > 0
                or not package_result["cross_linkage"]["linkage_pass"]
            )
        )
    )
    return 1 if hard_fail else 0


if __name__ == "__main__":
    sys.exit(main())
