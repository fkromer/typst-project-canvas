#!/usr/bin/env python3
"""Traceability checker for SPEC.md requirements vs. implementing artifacts.

Implements the machine-checkable part of the typst-template-spec-traceability skill:
- extracts requirement IDs from SPEC.md,
- scans the implementing artifacts for referenced IDs,
- reports dangling references (ID in code, missing in SPEC.md),
- reports uncovered requirements (ID in SPEC.md, never referenced in code),
- validates the line anchors used in TRACEABILITY.md hyperlinks.

Exit codes: 0 = no errors, 1 = dangling references or broken anchors.
Uncovered requirements are reported as warnings (they may be classified as
process/verified requirements; see the skill's SKILL.md).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
ID_RE = re.compile(r"\bR[A-Z]+-\d+\b")
ANCHOR_RE = re.compile(r"\[([^\]]+)\]\(([^)#\s]+)#L(\d+)\)")

# Artifacts scanned for requirement ID references (relative to repo root).
ARTIFACTS = [
    "lib.typ",
    "typst.toml",
    "template/main_en.typ",
    "template/main_de.typ",
    "template/business-plan-0.1.0.schema.json",
    "template/business-plan-0.2.0.schema.json",
    "template/data_company_en.json",
    "template/data_company_de.json",
    ".github/workflows/ci.yml",
    ".agents/skills/typst-template-spec-traceability/SKILL.md",
    "README.md",
]

# Requirements satisfied by process/analysis/governance rather than code
# annotations. Keep in sync with .agents/skills/typst-template-spec-traceability/SKILL.md.
PROCESS_IDS = {
    "RS-0", "RS-1", "RS-2", "RS-3", "RS-4", "RS-5", "RS-6", "RS-7", "RS-8",
    "RS-9",
    "RL-0", "RL-1", "RL-2",
    "RF-0",
    "RT-4",
    "RCI-1", "RCI-2",
}

# Requirements with no code change, but verified by a CI job or check.
VERIFIED_IDS = {
    "RE-0",       # english example data, validated as RC-3 in CI
    "RE-1",       # german example data, validated as RC-4 in CI
    "RE-2",       # english PDF generated + validated in CI build job
    "RE-3",       # german PDF generated + validated in CI build job
    "RE-4",       # full-time freelancer example data, validated as RC-5 in CI
    "RE-5",       # full-time freelancer PDF generated + validated in CI build job
    "RE-6",       # part-time freelancer example data, validated as RC-6 in CI
    "RE-7",       # part-time freelancer PDF generated + validated in CI build job
}


def main() -> int:
    spec = (REPO / "SPEC.md").read_text(encoding="utf-8")
    spec_ids = sorted(set(ID_RE.findall(spec)))

    combined = ""
    for rel in ARTIFACTS:
        path = REPO / rel
        if path.exists():
            combined += path.read_text(encoding="utf-8")
        else:
            print(f"warning: artifact missing: {rel}")

    code_ids = set(ID_RE.findall(combined))

    dangling = sorted(code_ids - set(spec_ids))
    uncovered = sorted(set(spec_ids) - code_ids)
    unexpected_uncovered = sorted(
        set(uncovered) - PROCESS_IDS - VERIFIED_IDS
    )

    errors = []

    if dangling:
        errors.append(
            "dangling references (ID used in code but not defined in SPEC.md): "
            + ", ".join(dangling)
        )

    # Validate TRACEABILITY.md line anchors.
    trace = REPO / "TRACEABILITY.md"
    if trace.exists():
        text = trace.read_text(encoding="utf-8")
        broken = []
        for target, rel, lineno in ANCHOR_RE.findall(text):
            path = REPO / rel
            if not path.is_file():
                broken.append(f"{rel} (file missing)")
                continue
            n_lines = len(path.read_text(encoding="utf-8").splitlines())
            if int(lineno) > n_lines:
                broken.append(f"{rel}#L{lineno} (file has {n_lines} lines)")
        if broken:
            errors.append(
                "broken TRACEABILITY.md line anchors: " + "; ".join(broken)
            )

    print(f"SPEC.md defines {len(spec_ids)} requirements: {', '.join(spec_ids)}")
    print(f"referenced in artifacts: {len(code_ids & set(spec_ids))}")
    if uncovered:
        print(f"unreferenced in artifacts ({len(uncovered)}): {', '.join(uncovered)}")
    if PROCESS_IDS & set(uncovered):
        print(f"  ok (process): {', '.join(sorted(PROCESS_IDS & set(uncovered)))}")
    if VERIFIED_IDS & set(uncovered):
        print(f"  ok (CI-verified): {', '.join(sorted(VERIFIED_IDS & set(uncovered)))}")
    if unexpected_uncovered:
        print(
            f"  GAP (annotation missing): {', '.join(unexpected_uncovered)}"
        )

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: no dangling references, all TRACEABILITY.md anchors resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
