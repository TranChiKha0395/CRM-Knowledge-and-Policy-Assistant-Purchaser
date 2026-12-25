r"""Purchaser Repository Automated Guardrails (SoD, 0% PII, Domain, Anti-Mock, CSV Schema, Links).

Enforced on every PR/push in CRM-Knowledge-and-Policy-Assistant-Purchaser:
1. Chinese Wall & Binary Ban: blocks 100 Sealed plaintext, 80 Challenges, secrets, and binary Office/PDF/archive files.
2. UTF-8 Hygiene: blocks UTF-8 BOM (\ufeff) across tracked text/code/data files.
3. SEC 02 / Hygiene: scans for Vietnamese PII, leftover [cite:], legacy IDs (CKPAOLD, SQUAD, [A1..D2]),
   inline LaTeX ($\rightarrow$, $\le$, $\ge$), and hardcoded local machine paths (file:///C:/, C:\\Users\\, /Users/).
4. SongNhat Domain Guard: blocks hallucinated e-commerce policy family mappings (e.g. POL-001 -> Doi tra, POL-002 -> Bao hanh, POL-003 -> Van chuyen).
5. Anti-Mock UAT Guard: flags periodic copy-paste score synthesis in UAT evaluation CSVs.
6. Markdown Relative Link Integrity: ensures all repo-relative Markdown links resolve to existing files.
7. DAT 01 / Muc 2: verifies exact UTF-8 CSV column contracts (21 cols Passages, 23 cols Critical Fields),
   max 6,000 Unicode chars, Sealed redaction, and G1 SHA-256 manifest integrity.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

EXCLUDE_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    "node_modules",
}

SCRIPT_PREFIXES = ("scripts/", "security/scripts/", "data/g1/scripts/")

FORBIDDEN_NAME_PATTERNS = [
    re.compile(r"(?i)100[_-]?sealed"),
    re.compile(r"(?i)sealed[_-]?plaintext"),
    re.compile(r"(?i)80[_-]?constructed[_-]?challenges"),
    re.compile(r"(?i)^\.env($|\.(?!example$))"),
    re.compile(r"(?i)\.(pem|key|p12|pfx)$"),
    re.compile(r"(?i)\.(docx|doc|xlsx|xls|pptx|ppt|pdf|zip|rar|7z|exe|dll)$"),
]

PII_PATTERNS = {
    "VN_PHONE": re.compile(r"(?<![\d:])(?:\+84|0)(?:3|5|7|8|9)(?:[ .-]?[0-9]){8}\b"),
    "UNAUTHORIZED_EMAIL": re.compile(
        r"[a-zA-Z0-9_.+-]+@(?!(?:songnhat\.vn|example\.com)\b)[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
        re.IGNORECASE,
    ),
    "CCCD_12_DIGITS": re.compile(r"\b0\d{11}\b"),
    "MST_10_DIGITS": re.compile(
        r"(?i)(?:mst|ma[_\s-]*so[_\s-]*thue|tax[_\s-]*id)[:\s#-]*\d{10}\b"
    ),
}

SECRET_PATTERNS = {
    "GITHUB_TOKEN": re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    "ATLASSIAN_TOKEN": re.compile(r"\bATATT3x[A-Za-z0-9_\-=]{20,}\b"),
    "GOOGLE_API_KEY": re.compile(r"\bAIzaSy[A-Za-z0-9_\-]{25,}\b"),
    "OPENAI_OR_LLM_KEY": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{20,}\b"),
    "SLACK_TOKEN": re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}\b"),
    "PRIVATE_KEY_HEADER": re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----"),
}

O1_ENABLED_PATTERN = re.compile(
    r"\b(?:OPTION_O1_ENABLED|ENABLE_O1_CONTEXT_IMPORT)\s*[:=]\s*true\b",
    re.IGNORECASE,
)

AI_ARTIFACT_PATTERN = re.compile(r"\[cite\s*:\s*[\d,\s]+\]", re.IGNORECASE)
LEGACY_ID_PATTERN = re.compile(r"\bCKPAOLD\b|\bSQUAD\b|\[(?:A[1-3]|B[1-3]|C[1-2]|D[1-2])\]")
INLINE_LATEX_PATTERN = re.compile(
    r"\$\s*\\(?:rightarrow|leftarrow|Rightarrow|Leftarrow|ge|le|geq|leq|neq|times|cdot)\b"
)
LOCAL_PATH_PATTERN = re.compile(
    r"file:///[A-Za-z]:/|[A-Za-z]:\\Users\\|(?<![A-Za-z0-9_])/Users/[A-Za-z0-9_.-]+/"
)
LIVE_VM_IP_PATTERN = re.compile(r"\b20\.46\.119\.178\b")
# Exact SHA-256 of signed historical line(s) permitted to retain the original G3 Batch 1 URL;
# any other line containing the live VM IP in the same file still fails [LIVE_IP_LEAK].
SIGNED_HISTORICAL_IP_LINE_ALLOWLIST: dict[str, set[str]] = {
    "uat/g3/ckpa-122/ckpa-122-p03-dot1-5rep-users-effort-report.md": {
        "845cd3af2186b72f17a4066a1a0527a7a83ea132810c03f73a02ac152b87eb7a",
    },
}
UNESCAPED_PIPE_RE = re.compile(r"(?<!\\)\|")
SHA256SUM_LINE_RE = re.compile(r"^([0-9a-fA-F]{64})\s+\*?(.+)$")
HALLUCINATED_DOMAIN_TEXT_PATTERN = re.compile(
    r"(?i)chính\s+sách\s+vận\s+chuyển|chính\s+sách\s+đổi\s+trả\s*(?:&|và)\s*hoàn\s+tiền|họ\s*1\s*\(\s*đổi\s+trả\s*\)|họ\s*3\s*\(\s*vận\s+chuyển\s*\)"
)

POLICY_FAMILY_KEYWORDS = {
    "POL-001": ("báo giá", "thương mại", "chiết khấu", "phê duyệt", "quotation", "commercial"),
    "POL-002": ("khách hàng", "dữ liệu", "thông tin", "customer", "pii", "bảo mật"),
    "POL-003": ("bảo hành", "sửa chữa", "rma", "kỹ thuật", "warranty"),
}

SCAN_EXTENSIONS = {".csv", ".json", ".log", ".md", ".tsv", ".txt", ".yaml", ".yml"}
BOM_CHECK_EXTENSIONS = SCAN_EXTENSIONS | {".py", ".sh"}
MD_LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)\r\n]+)\)")

PASSAGES_EXPECTED_HEADERS = [
    "passage_id",
    "document_id",
    "document_version_id",
    "title",
    "content",
    "source_ref",
    "page_number",
    "clause_ref",
    "language",
    "owner",
    "approver",
    "recorded_at",
    "published_at",
    "effective_from",
    "effective_to",
    "scope",
    "audience",
    "status",
    "supersedes",
    "has_essential_attachments",
    "record_action",
]

CRITICAL_FIELDS_EXPECTED_HEADERS = [
    "field_id",
    "policy_id",
    "policy_version_id",
    "document_version_id",
    "field_name",
    "field_type",
    "operator",
    "value",
    "unit",
    "currency",
    "approval_role",
    "time_limit",
    "exception_condition",
    "required_documents",
    "effective_from",
    "effective_to",
    "scope",
    "audience",
    "source_clause",
    "owner",
    "approver",
    "status",
    "record_action",
]

MAX_PASSAGE_CHARS = 6000

PILOT_EFFORT_EXPECTED_HEADERS = [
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
]
PILOT_EFFORT_SIGNATURE_COLS = {
    "pilot_arm",
    "lookup_seconds",
    "verify_seconds",
    "manual_rework_seconds",
    "is_lost_effort",
}
PILOT_EFFORT_FILENAME_RE = re.compile(r"(?i)pilot[-_]?effort")
VALID_PILOT_ARMS = {"arm_a_manual", "arm_b_ckpa"}
VALID_PILOT_OUTCOMES = {
    "resolved",
    "needs_referral",
    "manual_lookup_needed",
    "unused_or_abandoned",
}
ALLOWED_PURCHASER_REP_ACTORS = {
    "p1-my-van",
    "p2-huu-tai",
    "p3-chi-kha",
    "p4-tra-my",
    "p5-anh-khoa",
    "sn-usr-01",
    "sn-usr-02",
    "sn-usr-03",
    "sn-usr-04",
    "sn-usr-05",
}
SUPPLIER_ACTOR_DENY_RE = re.compile(
    r"(?i)(?:^|[-_\s])(s[1-5]|quyhai|haipq|independent_evaluator|supplier)(?:$|[-_\s])"
)


def iter_repo_files(root: Path) -> list[Path]:
    result: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
        for fname in filenames:
            result.append(Path(dirpath) / fname)
    return sorted(result)


def check_forbidden_files(files: list[Path], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for path in files:
        rel = path.relative_to(root).as_posix()
        for pat in FORBIDDEN_NAME_PATTERNS:
            if pat.search(path.name):
                errors.append(
                    f"[FORBIDDEN_FILE] {rel} violates Chinese Wall / binary / secret guardrail ({pat.pattern})"
                )
    return errors


def check_utf8_bom(files: list[Path], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for path in files:
        if path.suffix.lower() not in BOM_CHECK_EXTENSIONS:
            continue
        try:
            with path.open("rb") as fp:
                prefix = fp.read(3)
        except OSError:
            continue
        if prefix == b"\xef\xbb\xbf":
            rel = path.relative_to(root).as_posix()
            errors.append(f"[UTF8_BOM] {rel} starts with UTF-8 BOM (save as plain UTF-8 without BOM)")
    return errors


def check_pii_and_artifacts(files: list[Path], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for path in files:
        if path.suffix.lower() not in SCAN_EXTENSIONS:
            continue
        rel = path.relative_to(root).as_posix()
        if rel.startswith(SCRIPT_PREFIXES):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        in_code_fence = False
        table_expected_cols: int | None = None
        for line_no, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_code_fence = not in_code_fence
                table_expected_cols = None
            for kind, pat in PII_PATTERNS.items():
                for match in pat.findall(line):
                    errors.append(f"[PII_HIT] {rel}:{line_no} [{kind}] -> {match}")
            for kind, pat in SECRET_PATTERNS.items():
                if pat.search(line):
                    errors.append(f"[SECRET_LEAK] {rel}:{line_no} [{kind}] potential secret/token committed")
            if LIVE_VM_IP_PATTERN.search(line):
                allowed_hashes = SIGNED_HISTORICAL_IP_LINE_ALLOWLIST.get(rel, set())
                line_hash = hashlib.sha256(line.encode("utf-8")).hexdigest()
                if line_hash not in allowed_hashes:
                    errors.append(
                        f"[LIVE_IP_LEAK] {rel}:{line_no} unredacted live Pilot VM IP detected (use https://ckpa.id.vn or <LIVE_PILOT_VM_URL>)"
                    )
            if O1_ENABLED_PATTERN.search(line):
                errors.append(
                    f"[O1_SCOPE_VIOLATION] {rel}:{line_no} Option O1 MUST stay OFF in Base Scope (OPTION_O1_ENABLED=False)"
                )
            for art in AI_ARTIFACT_PATTERN.findall(line):
                errors.append(f"[AI_ARTIFACT] {rel}:{line_no} leftover citation tag -> {art}")
            for leg in LEGACY_ID_PATTERN.findall(line):
                errors.append(f"[LEGACY_ID] {rel}:{line_no} forbidden legacy identifier -> {leg}")
            for ltx in INLINE_LATEX_PATTERN.findall(line):
                errors.append(f"[INLINE_LATEX] {rel}:{line_no} forbidden inline LaTeX -> {ltx}")
            for lpath in LOCAL_PATH_PATTERN.findall(line):
                errors.append(
                    f"[LOCAL_PATH] {rel}:{line_no} hardcoded local machine path -> {lpath} (use repo-relative path)"
                )
            for dom in HALLUCINATED_DOMAIN_TEXT_PATTERN.findall(line):
                errors.append(
                    f"[WRONG_DOMAIN] {rel}:{line_no} hallucinated non-SongNhat policy domain -> '{dom}'"
                )

            if path.suffix.lower() == ".md" and not in_code_fence:
                if stripped.startswith("|") and stripped.endswith("|") and len(stripped) >= 2:
                    cols = len(UNESCAPED_PIPE_RE.split(stripped[1:-1]))
                    if table_expected_cols is None:
                        table_expected_cols = cols
                    elif cols != table_expected_cols:
                        errors.append(
                            f"[MD_TABLE_COLUMNS] {rel}:{line_no} Markdown table has {cols} column(s), expected {table_expected_cols}"
                        )
                else:
                    table_expected_cols = None

                for m in MD_LINK_PATTERN.finditer(line):
                    raw_target = m.group(1).strip().split()[0].strip("<>")
                    if not raw_target or raw_target.startswith(
                        ("#", "http://", "https://", "mailto:", "tel:", "conversation:", "file:")
                    ):
                        continue
                    clean_rel = unquote(raw_target.split("#")[0].split("?")[0]).strip()
                    if not clean_rel:
                        continue
                    resolved = (path.parent / clean_rel).resolve()
                    if not resolved.exists():
                        errors.append(
                            f"[BROKEN_LINK] {rel}:{line_no} relative link target does not exist -> {raw_target}"
                        )
    return errors


def _check_policy_family_mapping(rel: str, headers: list[str], rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    if "Policy_Family" not in headers or "Policy_Family_Name" not in headers:
        return errors
    for idx, row in enumerate(rows, 2):
        fam = (row.get("Policy_Family") or "").strip().upper()
        fam_name = (row.get("Policy_Family_Name") or "").strip()
        if fam in POLICY_FAMILY_KEYWORDS and fam_name:
            lower_name = fam_name.lower()
            if not any(kw in lower_name for kw in POLICY_FAMILY_KEYWORDS[fam]):
                errors.append(
                    f"[WRONG_DOMAIN] {rel}:{idx}: {fam} mapped to invalid domain '{fam_name}' "
                    f"(expected SongNhat {fam} domain)"
                )
    return errors


def _check_synthetic_uat_scores(rel: str, headers: list[str], rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    if len(rows) < 25:
        return errors
    score_cols = [h for h in headers if h.endswith("_Score") or h in ("Consensus_Note", "P4_UX_Observation_And_Feedback")]
    if len(score_cols) < 2:
        return errors
    signatures = [tuple((r.get(c) or "").strip() for c in score_cols) for r in rows]
    counts = Counter(signatures)
    top3_total = sum(cnt for _, cnt in counts.most_common(3))
    if len(counts) <= 4 and (top3_total / len(rows)) >= 0.85:
        errors.append(
            f"[NO_MOCK_VIOLATION] {rel}: {top3_total}/{len(rows)} rows repeat only {len(counts)} identical "
            f"score/comment templates — synthetic/mock UAT data is strictly prohibited!"
        )
    return errors


def _is_pilot_effort_csv(rel: str, headers: list[str]) -> bool:
    if headers == PILOT_EFFORT_EXPECTED_HEADERS:
        return True
    if PILOT_EFFORT_FILENAME_RE.search(Path(rel).name):
        return True
    header_set = {h.strip() for h in headers if h}
    return "pilot_arm" in header_set or len(header_set & PILOT_EFFORT_SIGNATURE_COLS) >= 2


def _check_pilot_effort_csv(rel: str, headers: list[str], rows: list[dict[str, str]]) -> list[str]:
    if not _is_pilot_effort_csv(rel, headers):
        return []
    if headers != PILOT_EFFORT_EXPECTED_HEADERS:
        return [
            f"[EFFORT_CSV_AUDIT] {rel}: header mismatch with 13-column PilotEffortLog schema "
            f"(got {len(headers)} cols: {headers[:6]})"
        ]
    errors: list[str] = []
    seen_tasks: set[str] = set()
    for idx, row in enumerate(rows, 2):
        task_id = (row.get("task_id") or "").strip()
        actor_id = (row.get("actor_id") or "").strip()
        arm = (row.get("pilot_arm") or "").strip()
        outcome = (row.get("outcome") or "").strip()

        if not task_id:
            errors.append(f"[EFFORT_CSV_AUDIT] {rel}:{idx} missing task_id")
        elif task_id in seen_tasks:
            errors.append(
                f"[EFFORT_CSV_AUDIT] {rel}:{idx} duplicate task_id '{task_id}' violates once-only counting"
            )
        else:
            seen_tasks.add(task_id)

        if not actor_id or SUPPLIER_ACTOR_DENY_RE.search(actor_id):
            errors.append(
                f"[EFFORT_CSV_AUDIT] {rel}:{idx} invalid or Supplier actor_id '{actor_id}' violates G3 SoD (0% S1-S5)"
            )
        elif actor_id.lower() not in ALLOWED_PURCHASER_REP_ACTORS:
            errors.append(
                f"[EFFORT_CSV_AUDIT] {rel}:{idx} unrecognized actor_id '{actor_id}' not in confirmed 5 Purchaser Rep Users"
            )
        if arm not in VALID_PILOT_ARMS:
            errors.append(f"[EFFORT_CSV_AUDIT] {rel}:{idx} invalid pilot_arm '{arm}'")
        if outcome not in VALID_PILOT_OUTCOMES:
            errors.append(f"[EFFORT_CSV_AUDIT] {rel}:{idx} invalid outcome '{outcome}'")

        try:
            lookup_s = int((row.get("lookup_seconds") or "").strip())
            verify_s = int((row.get("verify_seconds") or "").strip())
            rework_s = int((row.get("manual_rework_seconds") or "").strip())
            total_s = int((row.get("total_seconds") or "").strip())
        except ValueError:
            errors.append(f"[EFFORT_CSV_AUDIT] {rel}:{idx} missing or non-integer timing field")
            continue
        if min(lookup_s, verify_s, rework_s, total_s) < 0:
            errors.append(f"[EFFORT_CSV_AUDIT] {rel}:{idx} negative timing value")
        elif total_s < lookup_s + verify_s + rework_s:
            errors.append(
                f"[EFFORT_CSV_AUDIT] {rel}:{idx} total_seconds ({total_s}) < lookup+verify+rework ({lookup_s + verify_s + rework_s})"
            )
    return errors


def check_csv_contracts(files: list[Path], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for path in files:
        if path.suffix.lower() != ".csv":
            continue
        rel = path.relative_to(root).as_posix()
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as fp:
                reader = csv.DictReader(fp)
                headers = list(reader.fieldnames or [])
                rows = list(reader)
        except Exception as exc:
            errors.append(f"[CSV_READ_ERROR] {rel}: {exc}")
            continue

        lower_name = path.name.lower()
        is_fixture = "fixture" in lower_name

        if "policy_corpus" in lower_name or "passages" in lower_name:
            if headers != PASSAGES_EXPECTED_HEADERS:
                errors.append(
                    f"[CSV_SCHEMA] {rel}: header mismatch with 21-column PASSAGES_CSV_COLUMNS (got {len(headers)} cols)"
                )
            if not is_fixture:
                for idx, row in enumerate(rows, 2):
                    content = row.get("content") or ""
                    if len(content) > MAX_PASSAGE_CHARS:
                        errors.append(
                            f"[PASSAGE_TOO_LONG] {rel}:{idx}: {len(content)} > {MAX_PASSAGE_CHARS} Unicode chars"
                        )

        if "critical_fields" in lower_name or "criticalfields" in lower_name:
            if headers != CRITICAL_FIELDS_EXPECTED_HEADERS:
                errors.append(
                    f"[CSV_SCHEMA] {rel}: header mismatch with 23-column CRITICAL_FIELDS_CSV_COLUMNS (got {len(headers)} cols)"
                )

        if ("Partition" in headers or "Provisional_Partition" in headers) and "Question_VN" in headers:
            for idx, row in enumerate(rows, 2):
                part = (row.get("Partition") or "").upper()
                prov = (row.get("Provisional_Partition") or "").upper()
                if "SEAL" in part or "SEAL" in prov:
                    q_val = (row.get("Question_VN") or "").upper()
                    if "HIDDEN" not in q_val and "REDACTED" not in q_val:
                        errors.append(
                            f"[SEALED_LEAK] {rel}:{idx}: SEALED row Question_VN appears unredacted!"
                        )
                    for sensitive_col in ("Gold_Clause_IDs", "Gold_Critical_Field_IDs", "Expected_Behavior"):
                        if sensitive_col in headers:
                            val = (row.get(sensitive_col) or "").upper()
                            if val and not any(tag in val for tag in ("HIDDEN", "REDACTED", "[LOCKED")):
                                errors.append(
                                    f"[SEALED_LEAK] {rel}:{idx}: SEALED row column '{sensitive_col}' appears unredacted!"
                                )

        if not is_fixture:
            errors.extend(_check_policy_family_mapping(rel, headers, rows))
            errors.extend(_check_pilot_effort_csv(rel, headers, rows))
            if rel.startswith("uat/"):
                errors.extend(_check_synthetic_uat_scores(rel, headers, rows))

    return errors


def _sha256_utf8(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check_g1_manifests(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    bundles = [
        (
            "Family1",
            root / "data/g1/family1/Policy_Corpus_Family1.csv",
            root / "data/g1/family1/Critical_Fields_Family1.csv",
            root / "data/g1/family1/Source_URI_And_Checksum_Manifest_Family1.csv",
        ),
        (
            "FullG1",
            root / "data/g1/full/Policy_Corpus_G1_Full.csv",
            root / "data/g1/full/Critical_Fields_G1_Full.csv",
            root / "data/g1/full/Source_URI_And_Checksum_Manifest_G1_Full.csv",
        ),
    ]
    for label, pas_path, cf_path, man_path in bundles:
        if not (pas_path.exists() and cf_path.exists() and man_path.exists()):
            continue
        with pas_path.open("r", encoding="utf-8", newline="") as fp:
            pas_by_id = {r["passage_id"]: r for r in csv.DictReader(fp)}
        with cf_path.open("r", encoding="utf-8", newline="") as fp:
            cf_by_id = {r["field_id"]: r for r in csv.DictReader(fp)}
        with man_path.open("r", encoding="utf-8", newline="") as fp:
            man_rows = list(csv.DictReader(fp))
        if len(man_rows) != len(pas_by_id) + len(cf_by_id):
            errors.append(
                f"[G1_MANIFEST] {label}: manifest count {len(man_rows)} != {len(pas_by_id) + len(cf_by_id)}"
            )
        for idx, m in enumerate(man_rows, 2):
            src_rel = (m.get("source_uri") or "").replace("\\", "/")
            if not src_rel or not (root / src_rel).exists():
                errors.append(f"[G1_MANIFEST] {label} row {idx}: missing source_uri -> {src_rel}")
            rec_id = m.get("record_id") or ""
            if m.get("record_type") == "passage" and rec_id in pas_by_id:
                p = pas_by_id[rec_id]
                calc = _sha256_utf8(
                    f"{p['passage_id']}|{p['document_id']}|{p['document_version_id']}|"
                    f"{p['clause_ref']}|{p['content']}|{p['scope']}|{p['status']}"
                )
                if calc != m.get("sha256_checksum"):
                    errors.append(f"[G1_MANIFEST] {label} {rec_id}: SHA-256 mismatch")
            elif m.get("record_type") == "critical_field" and rec_id in cf_by_id:
                c = cf_by_id[rec_id]
                calc = _sha256_utf8(
                    f"{c['field_id']}|{c['policy_id']}|{c['policy_version_id']}|{c['field_type']}|"
                    f"{c['operator']}|{c['value']}|{c['unit']}|{c['currency']}|{c['approval_role']}|{c['status']}"
                )
                if calc != m.get("sha256_checksum"):
                    errors.append(f"[G1_MANIFEST] {label} {rec_id}: SHA-256 mismatch")
    return errors


def check_sha256sums_manifests(files: list[Path], root: Path = ROOT) -> list[str]:
    """Verify every SHA256SUMS.txt manifest (G1/G2/G3/G4) using LF-normalized bytes."""
    errors: list[str] = []
    for path in files:
        if path.name != "SHA256SUMS.txt":
            continue
        rel = path.relative_to(root).as_posix()
        entries = 0
        for line_no, raw_line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            stripped = raw_line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            m = SHA256SUM_LINE_RE.match(stripped)
            if not m:
                errors.append(f"[SHA256_MANIFEST] {rel}:{line_no} malformed SHA256SUMS entry -> {stripped[:80]}")
                continue
            entries += 1
            expected = m.group(1).lower()
            target_name = m.group(2).strip().replace("\\", "/")
            if target_name.startswith("./"):
                target_name = target_name[2:]
            target_path = path.parent / target_name
            if not target_path.exists():
                errors.append(f"[SHA256_MANIFEST] {rel}:{line_no} missing referenced file -> {target_name}")
                continue
            actual_lf = hashlib.sha256(target_path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
            if actual_lf != expected:
                errors.append(
                    f"[SHA256_MANIFEST] {rel}:{line_no} SHA-256 mismatch for {target_name} "
                    f"(expected {expected[:12]}, got {actual_lf[:12]})"
                )
        if entries == 0:
            errors.append(f"[SHA256_MANIFEST] {rel}: manifest contains 0 entries")
    return errors


ERROR_LOC_RE = re.compile(r"^\[[A-Z0-9_]+\]\s+([^\s:]+)(?::(\d+))?(.*)$")


def format_github_annotation(err: str) -> str:
    m = ERROR_LOC_RE.match(err)
    if not m:
        return f"::error::{err}"
    rel, line_no, _ = m.groups()
    if line_no:
        return f"::error file={rel},line={line_no}::{err}"
    return f"::error file={rel}::{err}"


def build_markdown_report(
    scanned_count: int,
    errors: list[str],
    category_counts: dict[str, int] | None = None,
) -> str:
    lines = ["## Purchaser Repo Guardrails Summary (CI v2)\n"]
    lines.append(f"- **Files scanned:** `{scanned_count}`")
    if not errors:
        lines.append("- **Verdict:** **PASS (0 violations)**\n")
    else:
        lines.append(f"- **Verdict:** **FAIL ({len(errors)} violation(s) — cần sửa trước khi merge)**\n")

    if category_counts:
        lines.append("| Guardrail Layer | Violations | Status |")
        lines.append("| :--- | :---: | :---: |")
        for label, cnt in category_counts.items():
            status = "PASS" if cnt == 0 else "FAIL"
            lines.append(f"| {label} | `{cnt}` | **{status}** |")
        lines.append("")

    if errors:
        lines.append("### Danh sách lỗi cần khắc phục")
        for err in errors[:50]:
            lines.append(f"- `{err}`")
        if len(errors) > 50:
            lines.append(f"- ... và `{len(errors) - 50}` lỗi khác.")
    return "\n".join(lines) + "\n"


def _write_step_summary(
    scanned_count: int,
    errors: list[str],
    category_counts: dict[str, int] | None = None,
) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return
    with open(summary_path, "a", encoding="utf-8") as fp:
        fp.write(build_markdown_report(scanned_count, errors, category_counts))


def run_all_checks_detailed(root: Path = ROOT) -> tuple[int, list[str], dict[str, int]]:
    files = iter_repo_files(root)
    c_forbidden = check_forbidden_files(files, root)
    c_bom = check_utf8_bom(files, root)
    c_content = check_pii_and_artifacts(files, root)
    c_csv = check_csv_contracts(files, root)
    c_g1 = check_g1_manifests(root)
    c_sha = check_sha256sums_manifests(files, root)

    category_counts = {
        "Chinese Wall & Binary Ban": len(c_forbidden),
        "UTF-8 No-BOM Hygiene": len(c_bom),
        "PII / Secrets / Live-IP / O1 / MD Links & Tables": len(c_content),
        "CSV Schemas (21/23), No-Mock & G3 Effort Audit": len(c_csv),
        "G1 Corpus Manifests": len(c_g1),
        "Repo SHA256SUMS.txt Manifests (G1-G4)": len(c_sha),
    }
    errors = c_forbidden + c_bom + c_content + c_csv + c_g1 + c_sha
    return len(files), errors, category_counts


def run_all_checks(root: Path = ROOT) -> tuple[int, list[str]]:
    scanned_count, errors, _ = run_all_checks_detailed(root)
    return scanned_count, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Purchaser Repo Automated Guardrails")
    parser.add_argument("--report-md", help="Optional path to write Markdown summary report")
    args = parser.parse_args(argv)

    scanned_count, errors, category_counts = run_all_checks_detailed(ROOT)
    _write_step_summary(scanned_count, errors, category_counts)
    if args.report_md:
        Path(args.report_md).write_text(
            build_markdown_report(scanned_count, errors, category_counts), encoding="utf-8"
        )

    print(f"Purchaser CI Guard scanned {scanned_count} file(s).")
    if errors:
        print(f"FAILED with {len(errors)} issue(s):")
        is_gha = os.environ.get("GITHUB_ACTIONS") == "true"
        for err in errors:
            print(f"  - {err}")
            if is_gha:
                print(format_github_annotation(err))
        return 1

    print(
        "PASSED: 0 forbidden/BOM files, 0 PII/secret/live-IP/AI/LaTeX/legacy/local-path/O1 hits, "
        "MD links & tables OK, SongNhat domain, No-Mock, 21/23 CSV, G3 Effort & all SHA-256 manifests verified."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
