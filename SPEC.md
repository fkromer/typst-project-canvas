# Specification

This specification is the single source of truth for the development and
maintenance of this `typst` template and defines:

- structure,
- data model,
- content,
- layout,
- features.

In addition this specification defines features related:

- tooling and
- Continuous Integration (CI).

An example showcases the templates capabilities.

## Requirements

This specification uses
[RFC2119 key words](https://www.rfc-editor.org/info/rfc2119/)
`MUST`, `MUST NOT`, `SHOULD` and `SHOULD NOT` to define requirement priorities.
Non-requirements (`MUST NOT`, `SHOULD NOT`) may be included by intent to
prevent hallucinations. Depending on the used model capabilities this
usually helps in improving the quality of generated results.

### Structure

- RS-0: The canvas structure of the Project Canvas framework by Antonio
  Nieto-Rodriguez
  ([The Project Canvas](https://hbr.org/2016/12/the-project-canvas),
  Harvard Business Review) MUST be considered. In particular the four
  quadrants — Fundamentals (why, what, how, when), People (sponsor,
  governance, team), Creation (schedule, budget, risks) and Value
  (benefits, metrics) — MUST be considered as a reference set of canvas
  fields.
- RS-1: The canvas structure of the Project Model Canvas by Fábio Ballarini
  ([Project Model Canvas](https://www.pmcanvas.com/)) MUST be considered as
  an additional reference set of canvas fields.
- RS-2: The canvas structure of the Project Canvas by Jim Kalbach
  ([Project Canvas](https://www.jimkalbach.com/wp-content/uploads/2015/08/ProjectCanvas-0.5.pdf))
  MUST be considered as an additional reference set of canvas fields.
- RS-3: The PDF referenced by
  [overthefence.com.de/project-canvas](https://overthefence.com.de/project-canvas/)
  (OTF Project Canvas) MUST be considered
  for the structure and the data content of the template. The template is
  downloadable in the following languages:

  | Language | PDF |
  | --- | --- |
  | English | [OTF-ProjectCanvas_EN.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_EN.pdf) |
  | German | [OTF-ProjectCanvas_DE.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_DE.pdf) |
  | Spanish | [OTF-ProjectCanvas_ES.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_ES.pdf) |
  | French | [OTF-ProjectCanvas_FR.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_FR.pdf) |
  | Dutch | [OTF-ProjectCanvas_NL.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_NL.pdf) |
  | Czech | [OTF-ProjectCanvas_CZ.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_CZ.pdf) |
  | Slovak | [OTF-ProjectCanvas_SK.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_SK.pdf) |
  | Russian | [OTF-ProjectCanvas_RU.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_RU.pdf) |
  | Vietnamese | [OTF-ProjectCanvas_VT.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_VT.pdf) |
  | Portuguese | [OTF-ProjectCanvas_PT.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_PT.pdf) |
  | Turkish | [OTF-ProjectCanvas_TK.pdf](https://overthefence.com.de/wp-content/download-canvas/OTF-ProjectCanvas_TK.pdf) |

  In particular its
  header fields (project title, created by, where/when) and its canvas fields
  (purpose, budget, team, environment, milestones, quality, result, customer,
  resources, risks and opportunities) MUST be considered. A screenshot of the
  English reference page is stored as spec input at
  `SPEC/otf-project-canvas-en-reference.png` (see `SPEC/README.md` for
  provenance).
- RS-4: The structures of proposals referenced in RS-0 to RS-3 MUST be
  analyzed. The structures MUST be merged, the user MUST be notified about
  potential structural conflicts and the user MUST be asked for confirmation
  before applying any structure related code changes. No official standard
  (e.g. ISO 21502, DIN 69901, PMBOK) defines the content of a project
  canvas; the referenced proposals are informal frameworks and their field
  sets MUST NOT be treated as normative.

### Data model

- RD-0: The data injected into the template MUST be defined in a JSON schema
  `template/project-canvas-0.1.0-schema.json`. This schema is defined by a
  human. The JSON schema MUST NOT be changed automatically without explicit
  human user confirmation.
- RD-1: The JSON schema MUST be consistent with the merged document
  structure (relates to RS-4): each canvas field is an entry of an ordered
  `fields` array with a `content` value and either a `caption` (the displayed
  field name, open set — any caption MUST be accepted and rendered as a
  captioned canvas cell) or a `key` identifying a standard field of the OTF
  Project Canvas (relates to RS-3, RD-6). A `caption` MUST either be a
  single text or a per-language object keyed by locale tags (RD-6); for a
  per-language caption object, the entry matching the selected language
  MUST be rendered automatically, with fallback to `en` (relates to RD-6).
  Duplicate captions MUST overwrite the earlier field of the same caption.
- RD-1a: One JSON schema MUST apply to all languages; the schema MUST NOT
  vary with the selected language (RD-6). Captions of extra fields (open
  set, this requirement) MUST be localized per language either through a
  per-language caption object (RD-1) or through the template locale
  dictionaries (RD-6), keyed by the caption as authored in the data; if a
  locale provides no translation for a caption, the authored caption MUST
  be used as-is.
- RD-2: The JSON schema MUST comply with
  [JSON schema version 2020-12](https://json-schema.org/draft/2020-12).
- RD-3: The JSON schema MUST support an optional `meta.title` property that
  defines the project title shown in the header band (RL-4), as well as the
  optional top-level metadata properties `created-by`, `created-where` and
  `created-when`. If any of the metadata properties is present, the template
  MUST render them as a metadata line in the header band. Each field
  content MUST either be a single text, an array of texts, or a per-language
  object keyed by locale tags (RD-6). An array MUST be rendered as a bullet
  list. For a per-language content object, the entry matching the selected
  language MUST be rendered automatically, with fallback to `en` and then to
  the first entry (relates to RD-6).
- RD-4: The canvas content is passed into the template via JSON based data
  loading (relates to RC-3). No other external data file format is used; the
  introduction of one MUST be confirmed by the user first.
- RD-5: The following canvas fields have been confirmed by the user as part
  of the merged reference structure (RS-4): `result` (what shall the project
  deliver?), `customer` (who is the project customer?), `team` (who should be
  part of the project?), `milestones` (which milestones are planned?) and
  `budget` (how much money is needed?). They map to the standard field keys
  `result`, `customer`, `team`, `milestones` and `budget` (relates to RD-6).
  The example data file (RE-0) MUST contain these fields. The set of canvas
  fields remains open beyond them (relates to RD-1).
- RD-6: The JSON schema MUST support a language switch via an optional
  `meta.locale` property (BCP-47 language tag). The enumeration MUST contain
  the languages of the downloadable OTF Project Canvas PDFs (RS-3):
  `en`, `de`, `es`, `fr`, `nl`, `cs`, `sk`, `ru`, `vi`, `pt` and `tr`. The
  locale MUST default to `en`. The selected locale MUST determine the
  localized canvas title and the localized captions of the standard fields
  (`key`). The translations MUST be taken from the PDFs referenced in RS-3.
  The locale MUST NOT affect user-provided content. An unknown locale MUST
  abort the compilation with an error.

### Content

- RC-0: The template MUST be structured as a Typst package library in
  `lib.typ` exposing at least:
  - `project-canvas`: renders the complete canvas document (OTF layout,
    RL-4),
  - `from-data`: renders the canvas from schema-compliant JSON data
    (RC-3),
  - `canvas-colors`, `canvas-fonts`, `otf-field-keys` and `otf-locales`:
    the design tokens and localization data of the layout (RL-4, RD-6).
- RC-1: The `project-canvas` function MUST accept an open set of named
  arguments (relates to RD-0 and RD-1). Named arguments whose name matches a
  standard field key (RD-6) MUST be placed in the fixed canvas slot of that
  key; all other named arguments MUST be rendered as extra captioned fields.
- RC-2: Built-in, human-readable template strings (e.g. the canvas title and
  the metadata labels) MUST be overridable via named arguments so that
  documents in any language can be produced.
- RC-3: The template MUST support
  [JSON based data loading](https://typst.app/docs/reference/data-loading/json/)
  for the canvas fields: a `from-data` function MUST map data compliant with
  the JSON schema (RD-0) onto the canvas (RC-1, RD-3, RD-4).
- RC-4: The example data file `template/project-canvas.json` MUST be
  compliant with the JSON schema defined in RD-0.

### Layout

- RL-0: Layouts of [typst/templates](https://github.com/typst/templates) SHOULD
  be considered.
- RL-1: Layouts of
  [typst universe (kind=templates, category=office+cv+thesis+report+book+layout)](https://typst.app/universe/search/?kind=templates&category=office+cv+thesis+report+book+layout)
  SHOULD be considered.
- RL-2: The canvas MUST be rendered as a single-page, landscape A4 grid in
  which every named field is displayed as a captioned cell.
- RL-3: The layouts of references related to RS-0 to RS-3 MUST be analyzed.
  The layout MUST be merged, the user MUST be notified about potential
  layout conflicts and the user MUST be asked for confirmation
  before applying any layout related code changes.
- RL-4: The layout of the PDF referenced in RS-3 (OTF Project Canvas, see the
  screenshot `SPEC/otf-project-canvas-en-reference.png`) MUST be
  considered in the merge process of RL-3. The following characteristics have
  been measured from the PDF (page 2) and MUST be considered:

  - Page format: single page, ISO-A series aspect ratio (√2), landscape
    (relates to RL-2).
  - Header band across the full width (top ~12% of the page height) with
    three zones: the canvas title as an orange badge (left), the project
    title field (center) and the metadata fields created by and
    where/when (right, on two lines).
  - A full-width purpose band below the header (~12% to ~24% of the page
    height).
  - Content grid below the purpose band with six equal columns (~15.5% of
    the page width each) and four rows (~19%, ~18%, ~19% and ~13% of the
    area below the purpose band), separated by thin gray rules.
  - Field placement: budget (column 1, rows 1–2) and team (column 2,
    rows 1–2) side by side; environment (column 3, rows 1–2); milestones
    (column 4, rows 1–3); quality (columns 5–6, row 1) with result
    (column 5) and customer (column 6) side by side spanning rows 2–3;
    resources (columns 1–2, row 3); risks and opportunities (column 3, row 3);
    time (full width, row 4 — deviating from the reference, where time
    occupies only column 1; confirmed by the user). The remaining cells are
    blank in the reference; extra captioned fields in this template are
    appended as full-width rows (confirmed by the user).
  - Accent colors used for the caption badges (solid fill with white
    lettering): orange (canvas title), purple (purpose), yellow (budget,
    team, resources), blue (environment, milestones, risks and
    opportunities), green (quality, result, customer), pink (time).
  - Typography: a hand-drawn style type family with multiple weights
    ("Instant", used in the PDF) for titles, captions and body text.

  The typeface "Instant" is not freely available; a freely licensed,
  visually similar typeface (or a configurable font set) SHOULD be used
  instead. The implementation MUST follow the RL-3 confirmation
  process. The following implementation decisions have been confirmed by
  the user: the layout is implemented as described above, and the hand-drawn
  typeface is approximated with the freely licensed Kalam family (SIL Open
  Font License) bundled in `fonts/`.

### Features

- RF-0: Use [`typst/packages`](https://github.com/typst/packages) as package
  reference when searching for features.
- RF-1: The template MUST support
  [PDF exports](https://typst.app/docs/reference/pdf/#command-line)
  (via the Command Line and the Web App).
- RF-2: The template MUST support PDF version 2.0.
  This requirement extends RF-1.
- RF-3: The template MUST be structured as a Typst package that complies with
  the packaging conventions of
  [typst/packages](https://github.com/typst/packages). In particular, the
  package root MUST contain a valid `typst.toml` manifest with the fields
  required by the package repository (`name`, `version`, `entrypoint`,
  `authors`, `license`, `description` and `compiler`) including a `template`
  section, so that new projects can be created with
  [`typst init`](https://typst.app/docs/reference/cli/#init).
- RF-4: During development the package MUST be usable from the repository
  checkout via the `@local` namespace, as documented in `README.md`.

## Example

- RE-0: An example data file `template/project-canvas.json` MUST be
  maintained that contains all canvas fields of the merged reference
  structure (RS-4) with realistic content. It MUST be compliant with RC-4.
- RE-1: An example document `template/project-canvas.typ` MUST be maintained
  that loads the example data file (RE-0) and renders the complete canvas
  (relates to RC-3).
- RE-2: A pdf export for the example document (RE-1) MUST be generated as
  `template/project-canvas.pdf` (PDF 2.0, related to RF-2).

## Tooling

- RT-0: The template MUST be compatible with typst version `0.15.1`.
- RT-1: [typstyle](https://github.com/typstyle-rs/typstyle) MUST be used for formatting.
- RT-2: The consistency of this specification MUST be validated using a LLM.
  In case of inconsistencies the user must be notified and confirm the
  resolution of inconsistencies.
- RT-3: [pdftotext](https://poppler.freedesktop.org/) (Poppler command line
  tool, e.g. from the `poppler-utils` package) MUST be used to verify the
  data mapping between the example data file (RE-0) / example document
  (RE-1) and the generated PDF output file (RE-2), e.g. that all field
  captions and their content are present in the export. The agent skill
  `.agents/skills/typst-template-pdf-export-validation/` MUST be used for the
  automated parts of this check.
- RT-4: Traceability between this specification and the implementing
  artifacts MUST be maintained in a traceability matrix `TRACEABILITY.md` at
  the repository root. Each requirement defined in this specification MUST be
  either referenced by its implementing artifact (via an annotation
  containing the requirement ID) or classified in `TRACEABILITY.md` as a
  process requirement (satisfied by workflow or analysis, not by code) or as
  verified by tooling or CI. Requirement IDs referenced in artifacts but not
  defined in this specification MUST be treated as errors. The agent skill
  `.agents/skills/typst-template-spec-traceability/` MUST be used for the
  automated parts of this check.
- RT-5: [jsonschema-cli](https://github.com/Stranger6667/jsonschema-rs)
  (Rust CLI of the `jsonschema` crate) MUST be used for the validation of the
  example data file (RE-0, see RC-4) against the JSON schema defined in
  RD-0. It MUST be installed from a prebuilt release binary in CI
  (e.g. the release assets of the tool's upstream repository) instead of
  being compiled from source; in particular, `cargo install` MUST NOT be
  used in CI. The binary version SHOULD be pinned to an explicit release tag.

## Continuous Integration (CI)

- RCI-0: A [GitHub Actions workflow](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows)
  MUST be created and exist.
- RCI-1: The workflows of references related to RL-0 and RL-1 MUST be analyzed.
  The workflows MUST be merged, the user MUST be notified about potential
  workflow conflicts and the user MUST be asked for confirmation
  before applying any code changes to the workflow related code.
- RCI-2: The GitHub Action
  [typstyle-action](https://github.com/typstyle-rs/typstyle-action) MUST be used.
- RCI-3: The CI MUST compile the example document (RE-1) into the PDF export
  (RE-2) using the typst version pinned in RT-0 and MUST verify that the
  export is a PDF 2.0 file (RF-2).
- RCI-4: The CI MUST create a new project from the template via
  `typst init` (RF-3, RF-4) and MUST compile the created project successfully
  as a smoke test.
- RCI-5: The example pdf (related to RE-2) and all per-locale PDFs (RCI-8)
  MUST be uploaded as artifacts.
- RCI-6: The code in `.github/workflows/` MUST NOT be changed without
  explicit user confirmation.
- RCI-7: The example data file (RE-0) MUST be validated against the JSON
  schema (RD-0) using jsonschema-cli (RT-5).
- RCI-8: The CI MUST compile the example document (RE-1) once per supported
  locale (RD-6, currently 11 languages) by switching the language via the
  `meta.locale` data property (RD-6), producing one PDF per language named
  `project-canvas-{locale}.pdf` (e.g. `project-canvas-de.pdf`). Each
  per-locale PDF MUST be verified to be a PDF 2.0 file (RF-2). The list of
  locales in the workflow MUST be kept in sync with the locale set of RD-6.
