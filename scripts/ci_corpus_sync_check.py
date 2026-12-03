"""Cross-Repo G1 Corpus SHA-256 Sync Verifier (CKPA-117 / Same Cleaned Corpus).

Verifies that the 14 authoritative G1 corpus files on Purchaser repo match
Song-Nhat/CRM-Knowledge-and-Policy-Assistant@develop byte-for-byte (SHA-256).
Uses Python stdlib only (Fail-Closed on network/auth error or any hash mismatch).
"""

from __future__ import annotations

import hashlib
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUPPLIER_RAW_BASE = os.environ.get(
    "SUPPLIER_RAW_BASE",
    "https://raw.githubusercontent.com/Song-Nhat/CRM-Knowledge-and-Policy-Assistant/develop",
)
SUPPLIER_REPO_TOKEN = os.environ.get("SUPPLIER_REPO_TOKEN", "").strip()

CORPUS_FILES = [
    "data/g1/full/Policy_Corpus_G1_Full.csv",
    "data/g1/full/Critical_Fields_G1_Full.csv",
    "data/g1/full/Source_URI_And_Checksum_Manifest_G1_Full.csv",
    "data/g1/sources/DOC-001_POL-CRM-01_Quotation_Commercial_Approval.md",
    "data/g1/sources/DOC-002_POL-CRM-03_Customer_Information_Handling.md",
    "data/g1/sources/DOC-003_POL-CRM-02_Warranty_and_Service_Routing.md",
    "data/g1/sources/DOC-004_SOP-CRM-QBG-01_Discount_GrossMargin.md",
    "data/g1/sources/DOC-005_SOP-CRM-KH-01_Customer_Verification_Update.md",
    "data/g1/sources/DOC-006_HDNT-B2B-SYN-2026_Framework_Contract.md",
    "data/g1/sources/DOC-007_CRM-STAFF-NOTES-SYN_Quotation_History.md",
    "data/g1/sources/DOC-008_DPA-B2B-SYN-2026_Customer_Data_Addendum.md",
    "data/g1/sources/DOC-009_SOP-CRM-BH-01_Warranty_Intake_Routing.md",
    "data/g1/sources/DOC-010_OEM-TERMS-SYN-2026_Manufacturer_Warranty_Terms.md",
    "data/g1/sources/DOC-011_CRM-STAFF-NOTES-BH_Warranty_History.md",
]


def _sha256_bytes(data: bytes) -> str:
    # Normalize optional UTF-8 BOM and CRLF -> LF for canonical content SHA-256 comparison.
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def verify_sync(
    root: Path = ROOT,
    raw_base: str = SUPPLIER_RAW_BASE,
    token: str = SUPPLIER_REPO_TOKEN,
) -> tuple[int, list[str]]:
    errors: list[str] = []
    matched = 0
    base = raw_base.rstrip("/")
    headers = {"User-Agent": "ckpa-corpus-sync-check/1.0"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    for rel in CORPUS_FILES:
        local_path = root / rel
        if not local_path.exists():
            errors.append(f"[MISSING_LOCAL] {rel}")
            continue
        local_hash = _sha256_bytes(local_path.read_bytes())
        url = f"{base}/{rel}"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                remote_bytes = resp.read()
        except (urllib.error.URLError, TimeoutError) as exc:
            hint = " (set SUPPLIER_REPO_TOKEN for private Song-Nhat repo)" if not token else ""
            errors.append(f"[FETCH_ERROR] {rel} ({url}): {exc}{hint}")
            continue

        remote_hash = _sha256_bytes(remote_bytes)
        if local_hash != remote_hash:
            errors.append(
                f"[SHA256_MISMATCH] {rel}: purchaser={local_hash[:12]} != supplier={remote_hash[:12]}"
            )
        else:
            matched += 1

    return matched, errors


def _write_summary(matched: int, errors: list[str]) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return
    lines = [
        "## Cross-Repo G1 Corpus SHA-256 Sync (`CKPA-117`)\n",
        f"- **Matched:** `{matched}/{len(CORPUS_FILES)}`",
        f"- **Verdict:** **{'PASS (0 drift)' if not errors else f'FAIL ({len(errors)} issue(s))'}**\n",
    ]
    for err in errors:
        lines.append(f"- `{err}`")
    with open(summary_path, "a", encoding="utf-8") as fp:
        fp.write("\n".join(lines) + "\n")


def main() -> int:
    matched, errors = verify_sync(ROOT, SUPPLIER_RAW_BASE)
    _write_summary(matched, errors)
    print(f"Cross-Repo Corpus Sync: {matched}/{len(CORPUS_FILES)} matched.")
    if errors:
        for err in errors:
            print(f"  - {err}")
        return 1
    print("PASSED: Purchaser and Supplier G1 corpus are 100% SHA-256 identical.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
