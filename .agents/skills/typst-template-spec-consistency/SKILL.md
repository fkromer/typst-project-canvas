---
name: typst-template-spec-consistency
description: Check SPEC.md of the typst-business-plan repository for internal consistency (RT-4), auto-resolve mechanical issues, ask the user about non-resolvable ones, and verify that template/, .github/, and README.md stay aligned with the spec. Use when asked to check/validate spec consistency, re-run the spec consistency prompt, or before/after making spec-driven changes.
license: MIT
metadata:
  spec-requirements: RT-4
  invocation: /skill:typst-template-spec-consistency
---

# SPEC.md consistency check (RT-4)

Invocation: `/skill:typst-template-spec-consistency [focus]`.

`SPEC.md` is the single source of truth of this repository (see `AGENTS.md`).
This skill implements the consistency workflow that was established in a prior
session and is required by SPEC.md RT-4: "The consistency of this specification
MUST be validated using a LLM. In case of inconsistencies the user must be
notified and confirm the resolution of inconsistencies."

## Workflow

1. **Read** `SPEC.md`, `AGENTS.md`, and `README.md` completely.
2. **Check the spec for internal consistency**, in particular:
   - dangling or wrong cross-references between requirement IDs
     (RS-*, RD-*, RC-*, RL-*, RF-*, RE-*, RT-*, RCI-*), e.g. a requirement
     "extends" itself or points to an ID that does not define what is claimed;
   - truncated sentences, grammar/spelling mistakes;
   - references to files that do not exist or have the wrong path/extension
     (e.g. `.typ` where a `.pdf` is meant);
   - contradictions between requirements (e.g. PDF 2.0 (RF-2) vs. PDF/A-3b and
     PDF/UA-1 (RF-3/RF-4), which require a PDF 1.4–1.7 base — the template
     resolves this by producing separate export profiles).
3. **Auto-resolve mechanical issues** directly in `SPEC.md`: typos,
   self-references, wrong cross-reference IDs, wrong file names/paths, wording
   that contradicts the actual artifacts. Report every applied fix.
4. **Ask the user for confirmation** about every inconsistency that is NOT
   mechanically resolvable (ambiguous intent, semantic spec changes, anything
   touching the JSON schema, see cautions below). Do not guess.
5. **Verify the implementation matches the spec** after any spec change:
   - `template/`: `lib.typ`, `template/main_en.typ`, `template/main_de.typ`,
     `template/business-plan-0.1.0.schema.json`, `template/data_company_en.json`,
     `template/data_company_de.json`;
   - `.github/workflows/ci.yml`;
   - `README.md`.
   Only change code after the user confirmed (required by RS-2, RL-2, RCI-2 for
   structure, layout, and workflow changes anyway).
6. **Report** a table of findings: issue, resolution (applied vs. needs
   confirmation), and affected files.
7. **Resolve** issues which depend on user confirmation. Update the code correspondingly.
8. **Generate and verify** PDF files using skill `typst-template-pdf-export-validation`.
