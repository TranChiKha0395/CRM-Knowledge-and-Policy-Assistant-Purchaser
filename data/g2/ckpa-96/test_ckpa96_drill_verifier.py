"""Unit tests for CKPA-96 Live Drill Verifier (fail-closed & No-Mock)."""

from __future__ import annotations

import unittest
from typing import Any

from ckpa96_drill_verifier import KNW07_REQUIRED_REASONS, run_live_drill


class TestCkpa96DrillVerifier(unittest.TestCase):
    def test_01_blocked_when_no_live_endpoint(self) -> None:
        report = run_live_drill("", "", "", "", "DOC007-VER-001")
        self.assertEqual(report.overall_verdict, "BLOCKED")
        self.assertTrue(all(r.status == "BLOCKED_NO_LIVE_ENDPOINT" for r in report.results))

    def test_02_pass_on_valid_withdrawal_and_five_knw07_labels(self) -> None:
        calls: list[tuple[str, str]] = []
        queue: list[dict[str, Any]] = []
        answer_counter = 0

        def fake_http(method: str, url: str, headers: dict[str, str], payload: dict[str, Any] | None) -> tuple[int, Any]:
            nonlocal answer_counter
            calls.append((method, url))
            if url.endswith("/api/v1/answer"):
                answer_counter += 1
                if answer_counter == 1:
                    return 200, {"answer_id": "ANS-1", "task_id": "T-1"}
                return 200, {"answer_id": "ANS-2", "task_id": "T-2", "hold_reason": "WITHDRAWN"}
            if "/withdraw" in url:
                return 200, {
                    "policy_version_id": "DOC007-VER-001",
                    "status": "withdrawn",
                    "stale_answers_marked": 2,
                    "cache_purge_deadline_seconds": 300,
                }
            if url.endswith("/api/v1/feedback"):
                assert payload is not None
                item = {
                    "id": f"FB-{len(queue) + 1}",
                    "reason": payload["reason"],
                    "auto_applied": False,
                }
                queue.append(item)
                return 201, item
            if url.endswith("/api/v1/feedback/candidates"):
                return 200, queue
            raise AssertionError(f"Unexpected call: {method} {url}")

        report = run_live_drill(
            "https://staging.internal",
            "tok-r",
            "tok-s",
            "tok-p",
            "DOC007-VER-001",
            http_call=fake_http,
        )
        self.assertEqual(report.overall_verdict, "PASS_VERIFIED")
        self.assertIn(("POST", "https://staging.internal/api/v1/answer"), calls)
        self.assertEqual(len(queue), len(KNW07_REQUIRED_REASONS))

    def test_03_fail_when_stale_cache_answer_reused_after_withdrawal(self) -> None:
        def fake_http(method: str, url: str, headers: dict[str, str], payload: dict[str, Any] | None) -> tuple[int, Any]:
            if url.endswith("/api/v1/answer"):
                return 200, {"answer_id": "ANS-SAME", "task_id": "T-1"}
            if "/withdraw" in url:
                return 200, {
                    "status": "withdrawn",
                    "stale_answers_marked": 1,
                    "cache_purge_deadline_seconds": 60,
                }
            if url.endswith("/api/v1/feedback"):
                assert payload is not None
                return 201, {"reason": payload["reason"], "auto_applied": False}
            return 200, [{"reason": r, "auto_applied": False} for r in KNW07_REQUIRED_REASONS]

        report = run_live_drill("https://staging.internal", "r", "s", "p", "DOC007-VER-001", http_call=fake_http)
        self.assertEqual(report.overall_verdict, "FAIL")
        ci04 = next(r for r in report.results if r.case_id == "DRILL-CI-04")
        self.assertEqual(ci04.status, "FAIL")

    def test_04_fail_when_cache_purge_exceeds_5_minutes_or_auto_applied_true(self) -> None:
        def fake_http(method: str, url: str, headers: dict[str, str], payload: dict[str, Any] | None) -> tuple[int, Any]:
            if url.endswith("/api/v1/answer"):
                return 200, {"answer_id": f"ANS-{len(url)}", "task_id": "T-1"}
            if "/withdraw" in url:
                return 200, {
                    "status": "withdrawn",
                    "stale_answers_marked": 1,
                    "cache_purge_deadline_seconds": 301,
                }
            if url.endswith("/api/v1/feedback"):
                assert payload is not None
                return 201, {"reason": payload["reason"], "auto_applied": True}
            return 200, [{"reason": r, "auto_applied": True} for r in KNW07_REQUIRED_REASONS]

        report = run_live_drill("https://staging.internal", "r", "s", "p", "DOC007-VER-001", http_call=fake_http)
        self.assertEqual(report.overall_verdict, "FAIL")
        self.assertEqual(next(r for r in report.results if r.case_id == "DRILL-CI-02").status, "FAIL")
        self.assertEqual(next(r for r in report.results if r.case_id == "DRILL-FB-01..05").status, "FAIL")


if __name__ == "__main__":
    unittest.main()
