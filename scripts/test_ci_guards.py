"""Unit tests for Purchaser CI Guardrails & PR Metadata Gatekeeper."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts import ci_pr_metadata_guard as pr_guard
from scripts import ci_purchaser_guard as repo_guard

VALID_PR_BODY = """
## Summary
Update security report.

## Related Jira Issue
- **Jira Key:** `CKPA-104`

## Evidence
- File: `security/g2/report.md`

## SoD & Compliance Checklist (Bắt buộc)
- [x] Không push thẳng main/develop
- [x] 0% PII thật
- [x] Không chứa plaintext 100 Sealed / 80 Challenges
- [x] Base Scope O1 = OFF
- [x] Không gán S4 review feat/
"""


class TestPrMetadataGuard(unittest.TestCase):
    def test_blocks_feature_branch_targeting_main(self):
        errs = pr_guard.validate_pr_metadata("main", "uat/CKPA-93-test", "[CKPA-93] test", VALID_PR_BODY)
        self.assertTrue(any("[WRONG_BASE_BRANCH]" in e for e in errs))

    def test_allows_develop_targeting_main(self):
        errs = pr_guard.validate_pr_metadata("main", "develop", "release: sync develop into main", "")
        self.assertEqual(errs, [])

    def test_blocks_missing_template_and_unchecked_sod(self):
        bad_body = "## Summary\nOnly summary\n## SoD & Compliance Checklist\n- [x] One\n- [ ] Two\n"
        errs = pr_guard.validate_pr_metadata("develop", "sec/CKPA-104-doc", "docs: update", bad_body)
        self.assertTrue(any("[PR_TEMPLATE]" in e for e in errs))
        self.assertTrue(any("[SOD_CHECKLIST]" in e for e in errs))

    def test_passes_valid_develop_pr(self):
        errs = pr_guard.validate_pr_metadata("develop", "sec/CKPA-104-doc", "[CKPA-104] docs", VALID_PR_BODY)
        self.assertEqual(errs, [])

    def test_role_to_path_scope_allows_valid_and_blocks_cross_role(self):
        ok_data = pr_guard.validate_pr_metadata(
            "develop", "data/CKPA-137-p12", "[CKPA-137] data", VALID_PR_BODY, ["data/g3/report.md"]
        )
        self.assertEqual(ok_data, [])

        ok_docs_qa = pr_guard.validate_pr_metadata(
            "develop",
            "docs/CKPA-149-qa",
            "[CKPA-149] qa",
            VALID_PR_BODY,
            ["governance/g4/cert.md", "scripts/audit_g3_effort_and_packages.py"],
        )
        self.assertEqual(ok_docs_qa, [])

        bad_cross = pr_guard.validate_pr_metadata(
            "develop", "policy/CKPA-128-audit", "[CKPA-128] policy", VALID_PR_BODY, ["security/g3/leak.md"]
        )
        self.assertTrue(any("[ROLE_SCOPE_VIOLATION]" in e for e in bad_cross))

        bad_docs_ci = pr_guard.validate_pr_metadata(
            "develop",
            "docs/CKPA-195-qa",
            "[CKPA-195] qa",
            VALID_PR_BODY,
            [".github/workflows/purchaser-ci.yml"],
        )
        self.assertTrue(any("[ROLE_SCOPE_VIOLATION]" in e for e in bad_docs_ci))

    def test_empty_changed_files_fails_closed(self):
        errs_empty = pr_guard.validate_pr_metadata("develop", "data/CKPA-137-p12", "[CKPA-137] data", VALID_PR_BODY, [])
        self.assertTrue(any("[ROLE_SCOPE_VIOLATION]" in e for e in errs_empty))

        errs_blank = pr_guard.validate_role_scope("policy/CKPA-128", ["  ", ""])
        self.assertTrue(any("[ROLE_SCOPE_VIOLATION]" in e for e in errs_blank))

    def test_workflow_review_gate_checks_head_sha_and_keeps_blocking_changes_requested(self):
        wf = Path(__file__).resolve().parent.parent / ".github" / "workflows" / "purchaser-ci.yml"
        text = wf.read_text(encoding="utf-8")
        self.assertIn("rec.state === 'APPROVED' && rec.commitId === headSha", text)
        self.assertIn("rec.state === 'CHANGES_REQUESTED'", text)
        self.assertIn("github.rest.pulls.get", text)
        self.assertIn("${{ github.workflow }}-${{ github.event_name }}-${{ github.ref }}", text)


class TestRepoGuard(unittest.TestCase):
    def test_detects_binary_bom_latex_localpath_and_broken_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "doc.docx").write_bytes(b"PK\x03\x04")
            (root / "bom.md").write_bytes(b"\xef\xbb\xbf# Title\n")
            (root / "bad.md").write_text(
                "Legacy CKPAOLD and $\\rightarrow$ and [x](file:///C:/Users/Admin/a.md) and [broken](./missing.md)\n",
                encoding="utf-8",
            )
            _, errs = repo_guard.run_all_checks(root)
            joined = "\n".join(errs)
            self.assertIn("[FORBIDDEN_FILE]", joined)
            self.assertIn("[UTF8_BOM]", joined)
            self.assertIn("[LEGACY_ID]", joined)
            self.assertIn("[INLINE_LATEX]", joined)
            self.assertIn("[LOCAL_PATH]", joined)
            self.assertIn("[BROKEN_LINK]", joined)

    def test_detects_wrong_policy_domain_and_synthetic_uat_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            uat_dir = root / "uat" / "g2"
            uat_dir.mkdir(parents=True)
            rows = ["Eval_ID,Policy_Family,Policy_Family_Name,U1_Score,U2_Score,Consensus_Note"]
            for i in range(1, 31):
                rows.append(f"E-{i:02d},POL-001,Chính sách Đổi trả & Hoàn tiền,4,4,Copy paste note")
            (uat_dir / "eval.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
            _, errs = repo_guard.run_all_checks(root)
            joined = "\n".join(errs)
            self.assertIn("[WRONG_DOMAIN]", joined)
            self.assertIn("[NO_MOCK_VIOLATION]", joined)

    def test_detects_secrets_o1_enabled_and_formats_gha_annotations(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fake_pat = "ghp_" + "A" * 36
            (root / "leak.md").write_text(
                f"token={fake_pat}\nOPTION_O1_ENABLED = True\n",
                encoding="utf-8",
            )
            _, errs = repo_guard.run_all_checks(root)
            joined = "\n".join(errs)
            self.assertIn("[SECRET_LEAK]", joined)
            self.assertIn("[O1_SCOPE_VIOLATION]", joined)
            ann = repo_guard.format_github_annotation("[O1_SCOPE_VIOLATION] leak.md:2 O1 must be OFF")
            self.assertEqual(ann, "::error file=leak.md,line=2::[O1_SCOPE_VIOLATION] leak.md:2 O1 must be OFF")

    def test_detects_live_ip_and_malformed_markdown_table_with_escaped_pipe_safe(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bad_table.md").write_text(
                "VM: https://20.46.119.178.sslip.io\n\n"
                "| A | B | C |\n"
                "| --- | --- | --- |\n"
                "| ok `x \\| y` | ok | ok |\n"
                "| truncated | only2 |\n",
                encoding="utf-8",
            )
            _, errs = repo_guard.run_all_checks(root)
            joined = "\n".join(errs)
            self.assertIn("[LIVE_IP_LEAK]", joined)
            self.assertIn("[MD_TABLE_COLUMNS]", joined)
            # Only line 6 (truncated row) should fail, not line 5 (escaped pipe)
            table_errs = [e for e in errs if "[MD_TABLE_COLUMNS]" in e]
            self.assertEqual(len(table_errs), 1)
            self.assertIn(":6 ", table_errs[0])

    def test_signed_historical_ip_allowlist_scopes_only_exact_signed_line(self):
        signed_rel = "uat/g3/ckpa-122/ckpa-122-p03-dot1-5rep-users-effort-report.md"
        real_file = Path(__file__).resolve().parent.parent / signed_rel
        signed_line = real_file.read_text(encoding="utf-8").splitlines()[21]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / signed_rel
            target.parent.mkdir(parents=True)
            # Only the exact signed line -> PASS
            target.write_text(f"# Header\n{signed_line}\n", encoding="utf-8")
            _, errs_ok = repo_guard.run_all_checks(root)
            self.assertEqual(errs_ok, [])

            # Adding a new unredacted IP line in the same file -> FAIL
            target.write_text(
                f"# Header\n{signed_line}\nExtra leak: https://20.46.119.178.sslip.io\n",
                encoding="utf-8",
            )
            _, errs_bad = repo_guard.run_all_checks(root)
            ip_errs = [e for e in errs_bad if "[LIVE_IP_LEAK]" in e]
            self.assertEqual(len(ip_errs), 1)
            self.assertIn(":3 ", ip_errs[0])

    def test_verifies_sha256sums_manifest_pass_and_mismatch(self):
        import hashlib

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "report.md"
            content = b"# Clean LF Report\nLine 2\n"
            target.write_bytes(content)
            good_hash = hashlib.sha256(content).hexdigest()
            (root / "SHA256SUMS.txt").write_text(f"{good_hash}  report.md\n", encoding="utf-8")
            _, errs = repo_guard.run_all_checks(root)
            self.assertEqual(errs, [])

            # Tamper file -> must fail SHA256_MANIFEST
            target.write_bytes(content + b"tampered\n")
            _, errs2 = repo_guard.run_all_checks(root)
            self.assertTrue(any("[SHA256_MANIFEST]" in e for e in errs2))

    def test_audits_g3_pilot_effort_csv_valid_and_violations(self):
        header = ",".join(repo_guard.PILOT_EFFORT_EXPECTED_HEADERS)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            good_csv = root / "effort_ok.csv"
            # Includes both exact sum (15) and valid extra recorded time (total=18 >= 15)
            good_csv.write_text(
                f"{header}\n"
                "EFF-1,TASK-01,ANS-1,p3-chi-kha,arm_b_ckpa,resolved,10,5,0,15,false,slot=P14,2026-12-24T12:00:00+07:00\n"
                "EFF-2,TASK-02,ANS-2,p4-tra-my,arm_a_manual,resolved,10,5,0,18,false,slot=P15,2026-12-25T08:00:00+07:00\n",
                encoding="utf-8",
            )
            _, errs_ok = repo_guard.run_all_checks(root)
            self.assertEqual(errs_ok, [])

            bad_csv = root / "effort_bad.csv"
            bad_csv.write_text(
                f"{header}\n"
                "EFF-1,TASK-DUP,ANS-1,s4-quyhai,arm_b_ckpa,resolved,10,5,0,10,false,note,2026-12-24T12:00:00+07:00\n"
                "EFF-2,TASK-DUP,ANS-2,unlisted-user,arm_b_ckpa,resolved,,5,0,5,false,note,2026-12-24T12:01:00+07:00\n",
                encoding="utf-8",
            )
            _, errs_bad = repo_guard.run_all_checks(root)
            joined = "\n".join(errs_bad)
            self.assertIn("Supplier actor_id", joined)
            self.assertIn("unrecognized actor_id 'unlisted-user'", joined)
            self.assertIn("duplicate task_id", joined)
            self.assertIn("total_seconds (10) < lookup+verify+rework (15)", joined)
            self.assertIn("missing or non-integer timing field", joined)

            # Drifted header in a pilot effort CSV must fail instead of silently skipping
            drifted_csv = root / "pilot_effort_drifted.csv"
            drifted_csv.write_text(
                "id,task_id,actor_id,pilot_arm,lookup_seconds,total_seconds\n"
                "EFF-9,TASK-9,p3-chi-kha,arm_b_ckpa,5,5\n",
                encoding="utf-8",
            )
            _, errs_drift = repo_guard.run_all_checks(root)
            self.assertTrue(any("header mismatch with 13-column PilotEffortLog schema" in e for e in errs_drift))


if __name__ == "__main__":
    unittest.main()
