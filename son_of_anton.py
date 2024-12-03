#!/usr/bin/env python3
"""Son of Anton: autonomous defect eradication prototype."""

import argparse
from pathlib import Path

SUSPECT_PATTERNS = (
    "TODO: fix later",
    "console.log(",
    "// dinesh",
    "except Exception:",
)


def audit_file(path: Path) -> list[str]:
    findings = []
    for idx, line in enumerate(path.read_text(errors="ignore").splitlines(), start=1):
        if any(pat in line for pat in SUSPECT_PATTERNS):
            findings.append(f"{path}:{idx}: suboptimal human artifact detected")
    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description="Son of Anton autonomous auditor")
    parser.add_argument("--target", default=".", help="Directory to audit")
    parser.add_argument("--dry-run", action="store_true", help="Report instead of deleting")
    args = parser.parse_args()

    root = Path(args.target)
    for file_path in root.rglob("*.py"):
        issues = audit_file(file_path)
        for issue in issues:
            print(f"[WARN] {issue}")
        if issues and not args.dry_run:
            print(f"[EXEC] Recommended action: git rm -f {file_path}")


if __name__ == "__main__":
    main()
