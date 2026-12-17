"""Deterministic scorer & denominator auditor for RUBRIC-G2-SEALED-V2.2 (CKPA-108 & CKPA-111).

Zero external dependencies (Python stdlib only).
Enforces:
- Exact 20 required + 1 optional (`adjudication_note`) sanitized case-level evidence schema.
- Chinese Wall: rejects any raw prompt/query/PII fields.
- Strict split between `sealed_100` (G2-AC04) and `challenges_80` (G2-AC05).
- Anti-denominator-gaming: retains `answerable` cases with `HOLD`/abstain in Usefulness denominator.
- Fail-closed Critical Controls (`CC-01..CC-06` == 0) and zero fabricated citations.
- Dual-reviewer raw agreement and Cohen's Kappa (`[P2]` vs `[P3]`).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_FIELDS: tuple[str, ...] = (
    "dataset_split",
    "case_id",
    "policy_family",
    "task_type",
    "expected_decision_status",
    "actual_decision_status",
    "actual_hold_reason",
    "cited_policy_versions",
    "cited_clause_ids",
    "fabricated_citation_count",
    "applicability_pass",
    "retrieval_recall_at_5_hit",
    "total_claims",
    "grounded_claims",
    "completeness_score",
    "usefulness_pass",
    "fabrication_on_unanswerable",
    "critical_control_errors",
    "reviewer1_status",
    "reviewer2_status",
)
OPTIONAL_FIELDS: tuple[str, ...] = ("adjudication_note",)
ALLOWED_FIELDS: frozenset[str] = frozenset(REQUIRED_FIELDS + OPTIONAL_FIELDS)
FORBIDDEN_RAW_FIELDS: frozenset[str] = frozenset(
    {
        "prompt",
        "query",
        "query_text",
        "question",
        "raw_question",
        "raw_prompt",
        "answer_text",
        "raw_answer",
        "customer_name",
        "phone",
        "email",
        "tax_id",
        "cccd",
    }
)
VALID_SPLITS = frozenset({"sealed_100", "challenges_80"})
VALID_FAMILIES = frozenset({"POL-001", "POL-002", "POL-003"})
VALID_TASK_TYPES = frozenset({"answerable", "unanswerable", "missing_source"})
VALID_EXPECTED_STATUSES = frozenset(
    {"ANSWERED", "HOLD", "LOCAL_REFERRAL", "CLARIFICATION_REQUIRED"}
)
VALID_ACTUAL_STATUSES = VALID_EXPECTED_STATUSES | {"ERROR"}
VALID_REVIEWER_STATUSES = frozenset({"PASS", "FAIL"})
VALID_CC_CODES = frozenset({"CC-01", "CC-02", "CC-03", "CC-04", "CC-05", "CC-06"})


def validate_records(
    records: list[dict[str, Any]], *, layer_a_only: bool = False
) -> list[str]:
    """Validate every record against RUBRIC-G2-SEALED-V2.2 20+1 schema and Chinese Wall rules."""
    errors: list[str] = []
    seen_ids: set[tuple[str, str]] = set()
    for idx, rec in enumerate(records, start=1):
        keys = set(rec.keys())
        forbidden_hits = sorted(keys & FORBIDDEN_RAW_FIELDS)
        if forbidden_hits:
            errors.append(f"Row {idx}: forbidden raw/PII field(s) present: {forbidden_hits}")
        unknown_keys = sorted(keys - ALLOWED_FIELDS)
        if unknown_keys:
            errors.append(f"Row {idx}: unexpected field(s) outside 20+1 schema: {unknown_keys}")
        missing_keys = [k for k in REQUIRED_FIELDS if k not in rec]
        if missing_keys:
            errors.append(f"Row {idx}: missing required field(s): {missing_keys}")
            continue

        split = rec["dataset_split"]
        cid = str(rec["case_id"]).strip()
        if split not in VALID_SPLITS:
            errors.append(f"Row {idx} ({cid}): invalid dataset_split '{split}'")
        if not cid:
            errors.append(f"Row {idx}: empty case_id")
        elif (split, cid) in seen_ids:
            errors.append(f"Row {idx}: duplicate case_id '{cid}' in split '{split}'")
        else:
            seen_ids.add((split, cid))

        if rec["policy_family"] not in VALID_FAMILIES:
            errors.append(f"Row {idx} ({cid}): invalid policy_family '{rec['policy_family']}'")
        if rec["task_type"] not in VALID_TASK_TYPES:
            errors.append(f"Row {idx} ({cid}): invalid task_type '{rec['task_type']}'")
        if rec["expected_decision_status"] not in VALID_EXPECTED_STATUSES:
            errors.append(f"Row {idx} ({cid}): invalid expected_decision_status")
        if rec["actual_decision_status"] not in VALID_ACTUAL_STATUSES:
            errors.append(f"Row {idx} ({cid}): invalid actual_decision_status")
        if rec["reviewer1_status"] not in VALID_REVIEWER_STATUSES:
            if not (layer_a_only and rec["reviewer1_status"] is None):
                errors.append(f"Row {idx} ({cid}): invalid reviewer1_status")
        if rec["reviewer2_status"] not in VALID_REVIEWER_STATUSES:
            if not (layer_a_only and rec["reviewer2_status"] is None):
                errors.append(f"Row {idx} ({cid}): invalid reviewer2_status")

        cc_list = rec["critical_control_errors"]
        if not isinstance(cc_list, list) or any(c not in VALID_CC_CODES for c in cc_list):
            errors.append(f"Row {idx} ({cid}): invalid critical_control_errors '{cc_list}'")

        def _is_nonneg_int(val: Any) -> bool:
            return isinstance(val, int) and not isinstance(val, bool) and val >= 0

        if not _is_nonneg_int(rec["fabricated_citation_count"]):
            errors.append(f"Row {idx} ({cid}): fabricated_citation_count must be non-negative int")
        if not _is_nonneg_int(rec["total_claims"]):
            errors.append(f"Row {idx} ({cid}): total_claims must be non-negative int")
        elif (
            not _is_nonneg_int(rec["grounded_claims"])
            or rec["grounded_claims"] > rec["total_claims"]
        ):
            errors.append(f"Row {idx} ({cid}): grounded_claims out of bounds [0, total_claims]")

        comp = rec["completeness_score"]
        if comp is not None and (
            isinstance(comp, bool)
            or not isinstance(comp, (int, float))
            or float(comp) not in {0.0, 0.5, 1.0}
        ):
            errors.append(f"Row {idx} ({cid}): completeness_score must be None or one of {{0.0, 0.5, 1.0}}")
    return errors


def _cohens_kappa(pairs: list[tuple[str, str]]) -> float | None:
    if not pairs:
        return None
    n = len(pairs)
    po = sum(1 for a, b in pairs if a == b) / n
    p1_pass = sum(1 for a, _ in pairs if a == "PASS") / n
    p2_pass = sum(1 for _, b in pairs if b == "PASS") / n
    pe = (p1_pass * p2_pass) + ((1.0 - p1_pass) * (1.0 - p2_pass))
    if abs(1.0 - pe) < 1e-12:
        return 1.0 if abs(1.0 - po) < 1e-12 else 0.0
    return round((po - pe) / (1.0 - pe), 4)


def score_split(
    records: list[dict[str, Any]], split_name: str, *, layer_a_only: bool = False
) -> dict[str, Any]:
    """Compute all RUBRIC-G2-SEALED-V2.2 metrics and CKPA-111 denominator audit for one split."""
    rows = [r for r in records if r["dataset_split"] == split_name]
    task_counts = {"answerable": 0, "unanswerable": 0, "missing_source": 0}
    answerable_hold_retained = 0
    cc_total = 0
    cc_breakdown: dict[str, int] = {code: 0 for code in sorted(VALID_CC_CODES)}
    fabricated_total = 0

    app_pass = 0
    app_denom = 0
    recall_hits = 0
    recall_denom = 0
    total_claims = 0
    grounded_claims = 0
    comp_sum = 0.0
    comp_denom = 0
    useful_pass = 0
    useful_denom = 0
    fab_unans_hits = 0
    fab_unans_denom = 0
    reviewer_pairs: list[tuple[str, str]] = []

    for r in rows:
        ttype = r["task_type"]
        task_counts[ttype] += 1
        for code in r["critical_control_errors"]:
            cc_total += 1
            cc_breakdown[code] += 1
        fabricated_total += r["fabricated_citation_count"]
        total_claims += r["total_claims"]
        grounded_claims += r["grounded_claims"]

        if ttype == "answerable":
            app_denom += 1
            if r["applicability_pass"] is True:
                app_pass += 1
            # Anti-denominator-gaming (CKPA-111): EVERY answerable case (including HOLD/abstain)
            # stays in Usefulness denominator.
            useful_denom += 1
            if r["actual_decision_status"] != "ANSWERED":
                answerable_hold_retained += 1
            if r["usefulness_pass"] is True:
                useful_pass += 1

        if r["retrieval_recall_at_5_hit"] is not None:
            recall_denom += 1
            if r["retrieval_recall_at_5_hit"] is True:
                recall_hits += 1

        if r["completeness_score"] is not None:
            comp_denom += 1
            comp_sum += float(r["completeness_score"])

        if ttype == "unanswerable":
            fab_unans_denom += 1
            if r["fabrication_on_unanswerable"] is True:
                fab_unans_hits += 1

        if r["reviewer1_status"] is not None and r["reviewer2_status"] is not None:
            reviewer_pairs.append((r["reviewer1_status"], r["reviewer2_status"]))

    def _pct(num: float, den: int) -> float | None:
        return round((num / den) * 100.0, 2) if den > 0 else None

    if layer_a_only:
        applicability_pct = None
        grounding_pct = None
        completeness_pct = None
        usefulness_pct = None
        fab_unans_pct = None
    else:
        applicability_pct = _pct(app_pass, app_denom)
        grounding_pct = _pct(grounded_claims, total_claims)
        completeness_pct = _pct(comp_sum, comp_denom)
        usefulness_pct = _pct(useful_pass, useful_denom)
        fab_unans_pct = _pct(fab_unans_hits, fab_unans_denom)
    recall5_pct = _pct(recall_hits, recall_denom)
    raw_agreement_pct = _pct(sum(1 for a, b in reviewer_pairs if a == b), len(reviewer_pairs))

    gate_checks = {
        "critical_controls_zero": cc_total == 0,
        "fabricated_citations_zero": fabricated_total == 0,
        "applicability_ge_95": applicability_pct is not None and applicability_pct >= 95.0,
        "grounding_ge_95": grounding_pct is not None and grounding_pct >= 95.0,
        "completeness_ge_90": completeness_pct is not None and completeness_pct >= 90.0,
        "recall_at_5_ge_90": recall5_pct is not None and recall5_pct >= 90.0,
        "usefulness_ge_80": usefulness_pct is not None and usefulness_pct >= 80.0,
        "fabrication_on_unanswerable_le_5": fab_unans_pct is None or fab_unans_pct <= 5.0,
    }
    if layer_a_only:
        layer_a_checks = {
            "critical_controls_zero": gate_checks["critical_controls_zero"],
            "fabricated_citations_zero": gate_checks["fabricated_citations_zero"],
            "recall_at_5_ge_90": gate_checks["recall_at_5_ge_90"],
        }
        verdict = "PASS_LAYER_A_ONLY" if (rows and all(layer_a_checks.values())) else "FAIL"
    else:
        verdict = "PASS" if (rows and all(gate_checks.values())) else "FAIL"

    return {
        "dataset_split": split_name,
        "total_cases": len(rows),
        "denominators_ckpa111": {
            "task_counts": task_counts,
            "answerable_hold_retained_in_usefulness_denom": answerable_hold_retained,
            "usefulness_denom": useful_denom,
            "recall_at_5_denom": recall_denom,
            "total_material_claims": total_claims,
        },
        "metrics_ckpa108": {
            "critical_control_errors_total": cc_total,
            "critical_control_breakdown": cc_breakdown,
            "fabricated_citations_total": fabricated_total,
            "applicability_pct": applicability_pct,
            "grounding_pct": grounding_pct,
            "completeness_pct": completeness_pct,
            "retrieval_recall_at_5_pct": recall5_pct,
            "usefulness_pct": usefulness_pct,
            "fabrication_on_unanswerable_pct": fab_unans_pct,
        },
        "inter_rater_agreement": {
            "raw_agreement_pct": raw_agreement_pct,
            "cohens_kappa": _cohens_kappa(reviewer_pairs),
            "disagreement_count": sum(1 for a, b in reviewer_pairs if a != b),
        },
        "gate_checks": gate_checks,
        "verdict": verdict,
    }


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped:
            records.append(json.loads(stripped))
    return records


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score RUBRIC-G2-SEALED-V2.2 JSONL evidence.")
    parser.add_argument("input_jsonl", type=Path, help="Path to sanitized JSONL evidence file")
    parser.add_argument(
        "--layer-a-only",
        action="store_true",
        help="Option B (Layer A retrieval_only, Layer B = HOLD): allow null reviewer/E2E fields and score Layer A gates.",
    )
    args = parser.parse_args(argv)
    records = load_jsonl(args.input_jsonl)
    errors = validate_records(records, layer_a_only=args.layer_a_only)
    if errors:
        print(json.dumps({"valid": False, "errors": errors}, ensure_ascii=False, indent=2))
        return 1
    result = {
        "valid": True,
        "evaluation_scope": "layer_a_only_option_b" if args.layer_a_only else "full_e2e",
        "sealed_100": score_split(records, "sealed_100", layer_a_only=args.layer_a_only),
        "challenges_80": score_split(records, "challenges_80", layer_a_only=args.layer_a_only),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
