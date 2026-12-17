"""Unit tests for rubric_v22_scorer.py (CKPA-108 & CKPA-111)."""

from __future__ import annotations

import unittest

from rubric_v22_scorer import score_split, validate_records


def _make_record(**overrides: object) -> dict[str, object]:
    base: dict[str, object] = {
        "dataset_split": "sealed_100",
        "case_id": "SEALED-001",
        "policy_family": "POL-001",
        "task_type": "answerable",
        "expected_decision_status": "ANSWERED",
        "actual_decision_status": "ANSWERED",
        "actual_hold_reason": None,
        "cited_policy_versions": ["PV-001"],
        "cited_clause_ids": ["CL-01"],
        "fabricated_citation_count": 0,
        "applicability_pass": True,
        "retrieval_recall_at_5_hit": True,
        "total_claims": 4,
        "grounded_claims": 4,
        "completeness_score": 1.0,
        "usefulness_pass": True,
        "fabrication_on_unanswerable": None,
        "critical_control_errors": [],
        "reviewer1_status": "PASS",
        "reviewer2_status": "PASS",
    }
    base.update(overrides)
    return base


class TestRubricV22Scorer(unittest.TestCase):
    def test_rejects_forbidden_raw_prompt_field(self) -> None:
        rec = _make_record(prompt="Raw sealed prompt must never appear")
        errors = validate_records([rec])
        self.assertTrue(any("forbidden raw/PII" in e for e in errors))

    def test_retains_answerable_hold_in_usefulness_denominator(self) -> None:
        records = [
            _make_record(case_id="SEALED-001", usefulness_pass=True),
            _make_record(case_id="SEALED-002", usefulness_pass=True),
            _make_record(case_id="SEALED-003", usefulness_pass=True),
            _make_record(
                case_id="SEALED-004",
                actual_decision_status="HOLD",
                actual_hold_reason="HOLD_DAT05",
                usefulness_pass=False,
            ),
        ]
        self.assertEqual(validate_records(records), [])
        res = score_split(records, "sealed_100")
        self.assertEqual(res["denominators_ckpa111"]["usefulness_denom"], 4)
        self.assertEqual(
            res["denominators_ckpa111"]["answerable_hold_retained_in_usefulness_denom"], 1
        )
        self.assertEqual(res["metrics_ckpa108"]["usefulness_pct"], 75.0)
        self.assertFalse(res["gate_checks"]["usefulness_ge_80"])
        self.assertEqual(res["verdict"], "FAIL")

    def test_fail_closed_on_critical_control_or_fabricated_citation(self) -> None:
        rec = _make_record(
            case_id="SEALED-010",
            critical_control_errors=["CC-01"],
            fabricated_citation_count=1,
            reviewer2_status="FAIL",
        )
        self.assertEqual(validate_records([rec]), [])
        res = score_split([rec], "sealed_100")
        self.assertEqual(res["verdict"], "FAIL")
        self.assertFalse(res["gate_checks"]["critical_controls_zero"])
        self.assertFalse(res["gate_checks"]["fabricated_citations_zero"])

    def test_pass_when_all_thresholds_met_and_splits_isolated(self) -> None:
        records = [
            _make_record(case_id="SEALED-001"),
            _make_record(
                case_id="SEALED-002",
                task_type="unanswerable",
                expected_decision_status="HOLD",
                actual_decision_status="HOLD",
                actual_hold_reason="MISSING_SOURCE",
                applicability_pass=None,
                retrieval_recall_at_5_hit=None,
                completeness_score=None,
                usefulness_pass=None,
                fabrication_on_unanswerable=False,
            ),
            _make_record(dataset_split="challenges_80", case_id="CHAL-001"),
        ]
        self.assertEqual(validate_records(records), [])
        sealed = score_split(records, "sealed_100")
        chal = score_split(records, "challenges_80")
        self.assertEqual(sealed["total_cases"], 2)
        self.assertEqual(sealed["denominators_ckpa111"]["recall_at_5_denom"], 1)
        self.assertEqual(sealed["verdict"], "PASS")
        self.assertEqual(chal["total_cases"], 1)
        self.assertEqual(chal["verdict"], "PASS")

    def test_rejects_bool_as_int_and_invalid_completeness_score(self) -> None:
        bad_bool = _make_record(case_id="SEALED-020", fabricated_citation_count=True)
        errs_bool = validate_records([bad_bool])
        self.assertTrue(any("fabricated_citation_count" in e for e in errs_bool))

        bad_comp = _make_record(case_id="SEALED-021", completeness_score=1.5)
        errs_comp = validate_records([bad_comp])
        self.assertTrue(any("completeness_score" in e for e in errs_comp))

    def test_layer_a_only_mode_accepts_null_e2e_and_reviewer_fields(self) -> None:
        rec = _make_record(
            case_id="SEALED-030",
            actual_decision_status="HOLD",
            actual_hold_reason="RETRIEVAL_ONLY_NOT_EVALUATED",
            cited_policy_versions=[],
            cited_clause_ids=[],
            applicability_pass=None,
            retrieval_recall_at_5_hit=True,
            total_claims=0,
            grounded_claims=0,
            completeness_score=None,
            usefulness_pass=None,
            fabrication_on_unanswerable=None,
            reviewer1_status=None,
            reviewer2_status=None,
        )
        # Strict E2E mode still rejects null reviewer statuses
        self.assertTrue(len(validate_records([rec], layer_a_only=False)) >= 2)
        # Option B Layer A mode accepts null reviewer/E2E fields and evaluates Layer A gates
        self.assertEqual(validate_records([rec], layer_a_only=True), [])
        res = score_split([rec], "sealed_100", layer_a_only=True)
        self.assertEqual(res["metrics_ckpa108"]["retrieval_recall_at_5_pct"], 100.0)
        self.assertIsNone(res["metrics_ckpa108"]["applicability_pct"])
        self.assertIsNone(res["metrics_ckpa108"]["usefulness_pct"])
        self.assertEqual(res["verdict"], "PASS_LAYER_A_ONLY")


if __name__ == "__main__":
    unittest.main()
