---
name: typst-business-plan-skills
description: Root index of the project skills for the typst-business-plan repository. Routes tasks to the specialized sub-skills in this directory; load the matching sub-skill and follow it. Sub-skills (paths relative to this skill directory) — 1) typst-template-spec-consistency/SKILL.md: check SPEC.md internal consistency (RT-4), keep template/, .github/, README.md aligned with the spec. 2) typst-template-spec-pdf-export/SKILL.md: generate/compile the example business-plan PDFs in both required profiles (PDF 2.0, PDF/A-3b + PDF/UA-1) from JSON example data (RE-2/RE-3, RF-1..RF-4). 3) typst-template-pdf-export-validation/SKILL.md: validate the generated PDF exports against their JSON data files — string content, locale-correct numbers (sums, saldo, balances, break-even, location totals), locale-correct headings (RT-5); use to validate/verify PDF output against the data, after regenerating the example PDFs, or before committing regenerated PDF artifacts. 4) typst-template-spec-traceability/SKILL.md: cross-reference SPEC.md requirement IDs with the implementing artifacts, detect dangling/uncovered requirements, maintain TRACEABILITY.md; use when asked to check/update traceability or before/after SPEC.md or implementation changes. Use this root skill when unsure which project skill applies or when asked about available project skills.
license: MIT
metadata:
  role: root-index
  sub-skills: typst-template-spec-consistency, typst-template-spec-pdf-export, typst-template-pdf-export-validation, typst-template-spec-traceability
---

# Project skills index (root)

This is the root skill of the `typst-business-plan` repository. It does not
contain its own workflow; it routes to the specialized sub-skills that live
next to it in this directory. All paths below are relative to this skill
directory.

## Sub-skills

| Sub-skill | Instructions | Purpose | Spec requirements |
|---|---|---|---|
| Spec consistency | `typst-template-spec-consistency/SKILL.md` | Check `SPEC.md` internal consistency (auto-resolve mechanical issues, ask about the rest) and verify `template/`, `.github/`, `README.md` stay aligned with the spec | RT-4 |
| PDF export | `typst-template-spec-pdf-export/SKILL.md` | Generate/compile the example business-plan PDFs from JSON example data in both required profiles (PDF 2.0 and PDF/A-3b + PDF/UA-1), plus the generic recipe for own data files | RE-2, RE-3, RF-1..RF-4 |
| PDF export validation | `typst-template-pdf-export-validation/SKILL.md` | Validate the generated example PDF exports against their JSON data files: all string content, all displayed and template-computed numbers in locale-correct formatting, and locale-correct section headings | RT-5, RE-2, RE-3 |
| Spec traceability | `typst-template-spec-traceability/SKILL.md` | Cross-reference SPEC.md requirement IDs with the implementing artifacts (lib.typ, typst.toml, template/, .github/workflows/), detect dangling references and uncovered requirements, maintain and validate `TRACEABILITY.md` (hyperlinked artifacts, line anchors, summary) | RT-6 |

Each sub-skill is also directly invocable as `/skill:<name>` (e.g.
`/skill:typst-template-pdf-export-validation`), which loads its full instructions
without going through this index.

## Routing

When a task matches one of the descriptions above, **read the corresponding
`SKILL.md`** (resolve the relative path against this skill directory) and
follow its workflow instead of improvising:

- "check/validate the spec" → `typst-template-spec-consistency/SKILL.md`
- "generate/build/export the business-plan PDF" → `typst-template-spec-pdf-export/SKILL.md`
- "validate/verify the PDF output against the data", "after regenerating the
  example PDFs", "before committing regenerated PDF artifacts" →
  `typst-template-pdf-export-validation/SKILL.md`
- "check/update traceability", "cross-reference requirements with the code",
  "verify requirement coverage", "fix dangling/missing REQ-ID annotations" →
  `typst-template-spec-traceability/SKILL.md`

Typical sequence: `typst-template-spec-pdf-export` (regenerate PDFs) followed by
`typst-template-pdf-export-validation` (confirm the rendered content matches the JSON
data) — e.g. whenever `lib.typ`, the schema, or the example data changed.
