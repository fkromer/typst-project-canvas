---
name: typst-template-pdf-export-validation
description: Validate the generated example business-plan PDF exports (template/company_en.pdf, template/company_de.pdf) against their JSON data files (template/data_company_en.json, template/data_company_de.json) — checks all string content, all displayed and template-computed numbers (sums, saldo, balances, break-even, location-matrix totals) in locale-correct formatting, and locale-correct section headings. Use when asked to validate/verify PDF output against the example data, after regenerating the example PDFs (RE-2/RE-3), or before committing regenerated PDF artifacts.
license: MIT
metadata:
  spec-requirements: RT-5, RE-2, RE-3
  invocation: /skill:typst-template-pdf-export-validation
---

# PDF export content validation (RE-2/RE-3, RT-5)

Invocation: `/skill:typst-template-pdf-export-validation`

`SPEC.md` requires the example PDF exports (RE-2, RE-3). This skill
implements RT-5: it validates that the **rendered PDF content matches the
JSON data files** — i.e. that every piece of example data actually made it
into the export, in the correct locale formatting. It complements (does not
replace) the compile-profile checks of RF-1..RF-4.

## Workflow

1. **(Re)generate the PDFs** if needed (typst 0.15.1, RT-0):
   ```sh
   # tracked artifacts: PDF/A-3b + PDF/UA-1 (RF-3, RF-4)
   typst compile --root . --pdf-standard a-3b,ua-1 template/main_en.typ
   typst compile --root . --pdf-standard a-3b,ua-1 template/main_de.typ
   # PDF 2.0 profile (RF-2) — compile into a scratch dir inside the repo
   # (snap-installed typst cannot write outside the project root)
   mkdir -p .tmptest
   typst compile --root . --pdf-standard 2.0 template/main_en.typ .tmptest/en2.pdf
   typst compile --root . --pdf-standard 2.0 template/main_de.typ .tmptest/de2.pdf
   rm -rf .tmptest
   ```
2. **Run the validation script** (requires `pdftotext` from poppler-utils):
   ```sh
   python3 .agents/skills/typst-template-pdf-export-validation/scripts/validate_pdf.py
   ```
   The script resolves the repo root itself; run it from anywhere.
3. **Interpret the result.** For each language it reports the data file's
   locale, the number of passed checks, and `errors`/`warnings`. Exit code is
   non-zero on errors.

## What is checked (per language)

1. PDF header/profile markers (`/StructTreeRoot` for PDF/UA as a warning).
2. `meta` present: title, subtitle, author(s), date.
3. Every string value of the JSON appears in the extracted PDF text
   (`meta.locale` is excluded — it is selector data, not rendered text).
   Matching tolerates Typst hyphenation (soft hyphens, hyphens eaten at line
   breaks) and pdftotext reordering of wrapped table cells (word-level and
   word-half fallbacks).
4. Every displayed number appears in **locale-correct formatting**
   (replicates `lib.typ` `format-number`/`format-money`: de/en/Swiss
   separators, currency symbols), including all values **computed by the
   template**: capital-requirements group sums + Gesamtbedarf, financing
   totals, liquidity row/column sums, saldo and monthly balances, break-even
   margin/quantity/revenue, location-matrix totals.
5. Locale correctness: all 17 section headings for the data file's locale
   (parsed live from the `lib.typ` translation tables, so they cannot drift)
   and the localized TOC title are present; headings of the *other* language
   (except ones identical in both) must be absent.

## Cautions

- The script only checks **text content**, not layout or visual correctness.
- Regenerated `template/main_*.pdf` are maintainer-committed artifacts
  (RE-2/RE-3); never commit scratch outputs.
- Do not modify `lib.typ` translation tables to make validation pass — a
  validation failure means either a rendering bug or stale PDFs; report to
  the user instead.
