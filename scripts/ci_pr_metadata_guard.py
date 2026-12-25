"""Automated GitHub Pull Request Governance & Template Gatekeeper.

Enforces SCRM Onboarding Guide & SoD PR rules automatically on GitHub Actions:
1. Base branch protection:
   - Feature/task PRs MUST target `develop`.
   - Only `develop` or `release/*` / `hotfix/*` branches may target `main`.
2. Branch prefix convention (for PRs targeting `develop`):
   - Must start with `gov/`, `policy/`, `data/`, `uat/`, `sec/`, `docs/`, `fix/`, `chore/`, or `ci/`.
3. PR Template & SoD Checklist (for PRs targeting `develop`):
   - PR description must include `## Related Jira Issue`, `## Evidence`, and `## SoD & Compliance Checklist`.
   - Inside `## SoD & Compliance Checklist`, all checkboxes must be checked (`[x]`, at least 5 items, 0 unchecked `[ ]`).
   - Blocks legacy `CKPAOLD` or `SQUAD` in PR title/body.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

ALLOWED_DEV_PREFIXES = (
    "gov/",
    "policy/",
    "data/",
    "uat/",
    "sec/",
    "docs/",
    "fix/",
    "chore/",
    "ci/",
)

# Role-based directory boundaries (RFP Muc 11 / SoD)
ROLE_PATH_ALLOWLIST: dict[str, tuple[str, ...]] = {
    "gov/": ("governance/", "docs/", "README.md"),
    "policy/": ("policy/", "docs/"),
    "data/": ("data/", "docs/"),
    "uat/": ("uat/", "docs/"),
    "sec/": ("security/", "docs/"),
    "ci/": (".github/", "scripts/", ".gitattributes", "docs/", "README.md"),
}

# `docs/` (used by [S4] & cross-role documentation) must not alter CI workflows or CI guardrails
DOCS_FORBIDDEN_PREFIXES = (".github/", "scripts/ci_", ".gitattributes")

REQUIRED_PR_SECTIONS = (
    "## Related Jira Issue",
    "## Evidence",
    "## SoD & Compliance Checklist",
)

LEGACY_PATTERN = re.compile(r"\bCKPAOLD\b|\bSQUAD\b")
CHECKED_BOX_RE = re.compile(r"^\s*-\s*\[[xX]\]\s+\S+", re.MULTILINE)
UNCHECKED_BOX_RE = re.compile(r"^\s*-\s*\[\s\]\s+\S+", re.MULTILINE)


def validate_role_scope(head_ref: str, changed_files: list[str] | None) -> list[str]:
    if not changed_files:
        return [
            "[ROLE_SCOPE_VIOLATION] Danh sách tệp thay đổi (`changed_files`) bị thiếu hoặc rỗng — fail-closed."
        ]
    head = (head_ref or "").strip()
    errors: list[str] = []
    cleaned = [f.strip().replace("\\", "/") for f in changed_files if f and f.strip()]
    if not cleaned:
        return [
            "[ROLE_SCOPE_VIOLATION] Danh sách tệp thay đổi (`changed_files`) bị thiếu hoặc rỗng — fail-closed."
        ]

    for prefix, allowed_paths in ROLE_PATH_ALLOWLIST.items():
        if head.startswith(prefix):
            for fpath in cleaned:
                if not any(fpath == ap or fpath.startswith(ap) for ap in allowed_paths):
                    errors.append(
                        f"[ROLE_SCOPE_VIOLATION] Nhánh `{head}` (phạm vi `{prefix}`) không được sửa tệp ngoài vùng: "
                        f"`{fpath}` (chỉ cho phép: {', '.join(allowed_paths)})."
                    )
            return errors

    if head.startswith("docs/"):
        for fpath in cleaned:
            if any(fpath == fp or fpath.startswith(fp) for fp in DOCS_FORBIDDEN_PREFIXES):
                errors.append(
                    f"[ROLE_SCOPE_VIOLATION] Nhánh `docs/` không được sửa hạ tầng CI/CODEOWNERS: `{fpath}` (dùng nhánh `ci/`)."
                )
    return errors


def validate_pr_metadata(
    base_ref: str,
    head_ref: str,
    title: str,
    body: str,
    changed_files: list[str] | None = None,
) -> list[str]:
    errors: list[str] = []
    base = (base_ref or "").strip()
    head = (head_ref or "").strip()
    pr_title = (title or "").strip()
    pr_body = body or ""

    if LEGACY_PATTERN.search(pr_title) or LEGACY_PATTERN.search(pr_body):
        errors.append(
            "[LEGACY_ID] Tiêu đề hoặc mô tả PR chứa mã cũ bị cấm (`CKPAOLD` / `SQUAD`). Chỉ sử dụng mã `CKPA`."
        )

    if base == "main":
        if head != "develop" and not head.startswith(("release/", "hotfix/")):
            errors.append(
                f"[WRONG_BASE_BRANCH] Nhánh `{head}` KHÔNG được mở PR thẳng vào `main`! "
                "Vui lòng đổi Base branch sang `develop` (chỉ `develop` hoặc `release/*` mới được merge vào `main`)."
            )
        return errors

    if base == "develop":
        if not head.startswith(ALLOWED_DEV_PREFIXES):
            errors.append(
                f"[BRANCH_PREFIX] Tên nhánh `{head}` chưa đúng chuẩn tiền tố vai trò "
                f"({', '.join(ALLOWED_DEV_PREFIXES)})."
            )

        for section in REQUIRED_PR_SECTIONS:
            if section.lower() not in pr_body.lower():
                errors.append(
                    f"[PR_TEMPLATE] Mô tả PR thiếu mục bắt buộc `{section}` theo `.github/PULL_REQUEST_TEMPLATE.md`."
                )

        m = re.search(
            r"##\s*SoD\s*&\s*Compliance\s*Checklist[^\n]*\n(.*?)(?=\n##\s+|\Z)",
            pr_body,
            flags=re.IGNORECASE | re.DOTALL,
        )
        if m:
            sod_block = m.group(1)
            checked = len(CHECKED_BOX_RE.findall(sod_block))
            unchecked = len(UNCHECKED_BOX_RE.findall(sod_block))
            if unchecked > 0:
                errors.append(
                    f"[SOD_CHECKLIST] Còn `{unchecked}` mục chưa tích `[x]` trong `## SoD & Compliance Checklist`."
                )
            if checked < 5:
                errors.append(
                    f"[SOD_CHECKLIST] Mục `## SoD & Compliance Checklist` cần tích đủ tối thiểu `5/5` mục `[x]` (hiện có `{checked}`)."
                )

        if changed_files is not None:
            errors.extend(validate_role_scope(head, changed_files))

    return errors


def build_summary_md(
    base_ref: str,
    head_ref: str,
    errors: list[str],
    changed_count: int | None = None,
) -> str:
    lines = ["## PR Governance, Role-Scope & SoD Checklist Gate (CI v2)\n"]
    lines.append("| Check | Value |")
    lines.append("| :--- | :--- |")
    lines.append(f"| **Route** | `{head_ref}` -> `{base_ref}` |")
    if changed_count is not None:
        lines.append(f"| **Changed Files** | `{changed_count}` |")
    verdict = "**PASS**" if not errors else f"**FAIL ({len(errors)} lỗi quản trị PR)**"
    lines.append(f"| **Verdict** | {verdict} |\n")
    if errors:
        for err in errors:
            lines.append(f"- {err}")
    return "\n".join(lines) + "\n"


def _write_summary(
    base_ref: str,
    head_ref: str,
    errors: list[str],
    changed_count: int | None = None,
) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return
    with open(summary_path, "a", encoding="utf-8") as fp:
        fp.write(build_summary_md(base_ref, head_ref, errors, changed_count))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="PR Governance & SoD Checklist Gatekeeper")
    parser.add_argument("--report-md", help="Optional path to write Markdown summary report")
    parser.add_argument(
        "--changed-files",
        default="",
        help="Optional newline-separated list of changed repo-relative paths for Role-to-Path scope check",
    )
    args = parser.parse_args(argv)

    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path or not os.path.exists(event_path):
        print("No GITHUB_EVENT_PATH detected; skipping PR metadata check outside pull_request event.")
        return 0

    with open(event_path, "r", encoding="utf-8") as fp:
        payload = json.load(fp)

    pr = payload.get("pull_request")
    if not pr:
        print("Event payload is not a pull_request; skipping PR metadata gate.")
        return 0

    base_ref = pr.get("base", {}).get("ref", "")
    head_ref = pr.get("head", {}).get("ref", "")
    title = pr.get("title", "")
    body = pr.get("body") or ""
    changed_files = [line.strip() for line in (args.changed_files or "").splitlines() if line.strip()]

    errors = validate_pr_metadata(base_ref, head_ref, title, body, changed_files=changed_files)
    changed_count = len(changed_files) if base_ref == "develop" or changed_files else None
    _write_summary(base_ref, head_ref, errors, changed_count)
    if args.report_md:
        with open(args.report_md, "w", encoding="utf-8") as fp:
            fp.write(build_summary_md(base_ref, head_ref, errors, changed_count))

    print(f"Checking PR metadata: {head_ref} -> {base_ref}")
    if errors:
        print(f"PR Governance Gate FAILED with {len(errors)} issue(s):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("PR Governance Gate PASSED (valid target branch, prefix, template sections & 5/5 SoD checklist).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
