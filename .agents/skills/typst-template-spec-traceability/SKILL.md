---
name: typst-template-spec-traceability
description: Cross-reference SPEC.md requirements (RS-/RD-/RC-/RL-/RF-/RE-/RT-/RCI-* IDs) with the implementing source artifacts (lib.typ, typst.toml, template/, .github/workflows/), detect dangling references and uncovered requirements, maintain and validate TRACEABILITY.md (hyperlinked artifacts with line anchors, status legend, summary table). Use when asked to check/update traceability, add REQ-ID annotations, verify requirement coverage, or before/after SPEC.md or implementation changes.
license: MIT
metadata:
  spec-requirements: RT-6
  invocation: /skill:typst-template-spec-traceability
---

# Spec traceability check (requirements ↔ code)

Invocation: `/skill:typst-template-spec-traceability [focus]`

This skill implements SPEC.md RT-6: traceability between the specification
and the implementing artifacts. `SPEC.md` is the single source of truth of
this repository (see `AGENTS.md`);
every requirement carries a stable ID (`RS-*`, `RD-*`, `RC-*`, `RL-*`, `RF-*`,
`RE-*`, `RT-*`, `RCI-*`). This skill implements the traceability workflow
established in a prior session: it bidirectionally maps requirement IDs to the
artifacts that implement or verify them and maintains `TRACEABILITY.md`.

## Artifacts scanned

- `lib.typ`, `typst.toml`
- `template/main_en.typ`, `template/main_de.typ`
- `template/business-plan-0.1.0.schema.json`,
  `template/business-plan-0.2.0.schema.json`
- `template/data_company_en.json`, `template/data_company_de.json`
- `.github/workflows/*.yml`
- `README.md` (documentation-level evidence only)

## Workflow

1. **Read** `SPEC.md` completely and extract all requirement IDs with the
   regex `\bR[A-Z]+-\d+\b`.
2. **Run the checker** script (resolves relative to this skill directory):
   `python3 scripts/traceability_check.py`
   It reports:
   - **dangling references** — an ID cited in an artifact that does not exist
     in `SPEC.md` (always an error, exit code 1);
   - **uncovered requirements** — a `MUST` requirement ID never referenced in
     any artifact;
   - **broken line anchors** — `TRACEABILITY.md` hyperlinks of the form
     `file#L<n>` whose target file is shorter than `<n>` lines (anchors drift
     when code changes; they must be refreshed).
3. **Classify** requirements that cannot or need not be referenced in code:
   - 🤝 **process** — analysis/governance requirements satisfied by workflow,
     not by code. Current known set: RS-0..RS-2, RL-0..RL-2, RF-0, RT-4,
     RCI-1, RCI-2. Extend this list only with the user's consent and record
     the rationale in `TRACEABILITY.md`.
   - 🔎 **verified** — no code change, but a CI job or check verifies them
     (e.g. generated PDFs validated in the `build` job).
   - ⚠️ **gap** — implemented, but the artifact lacks the `REQ-ID` annotation.
     Fix by adding a concise annotation next to the implementation
     (e.g. `// RC-0, RC-1, RC-2` in `lib.typ`, `# RT-2` in `ci.yml`,
     `(SPEC.md RT-0)` in `typst.toml`). Do **not** claim compliance in
     annotations when only documentation exists (e.g. RD-3/RD-4 need actual
     IDSA/IDS evidence, not comments).
   - ✅ **covered** — the artifact contains the requirement ID.
4. **Update `TRACEABILITY.md`** so it matches the scan:
   - one table per `SPEC.md` section (RS, RD, RC, RL, RF, RI, RE, RT, RCI),
     columns: ID / requirement summary / artifact(s) / status / notes;
   - artifacts as hyperlinks; source files use GitHub-style line anchors
     (`lib.typ#L7`) pointing to the annotated location — always re-derive
     line numbers with `grep -n` after any code change, never guess;
   - summary table with per-section counts and a total row; counts must equal
     the number of requirements per section in `SPEC.md`;
   - the legend and the closing paragraph explaining remaining gaps.
5. **Verify** after edits:
   - re-run `python3 scripts/traceability_check.py` (exit 0, no dangling refs);
   - `rg -o '\bR[A-Z]+-\d+\b' SPEC.md` vs. the same over the artifacts —
     the only IDs allowed to be unreferenced are the classified
     process/verified ones;
   - if `template/*.json` was touched, confirm it still parses
     (`python3 -c "import json; json.load(open('...'))"`) and, if `lib.typ`
     or `template/*.typ` changed, that `typst compile` still succeeds
     (or delegate to skill `typst-template-spec-pdf-export`).
6. **Report** a table: requirement, status before → after, artifact(s), and
   any annotations added. List every line-anchor refresh explicitly.

## Cautions

- Per `AGENTS.md`, `SPEC.md` wins: never invent requirement IDs. If a needed
  ID is missing, propose the `SPEC.md` addition and wait for user
  confirmation.
- Per RCI-1, `.github/workflows/` MUST NOT be changed without explicit user
  confirmation — adding annotations there counts as a change and needs the
  user's go-ahead.
- Annotations are documentation only: adding `// RD-3` somewhere does not
  make the code IDSA-compliant. Distinguish "referenced" from "complied with"
  in the notes column.
