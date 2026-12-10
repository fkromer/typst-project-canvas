---
name: json-schema-diff
description: Semantically diff two or more JSON schema files (*.schema.json, e.g. template/business-plan-0.1.0.schema.json vs template/business-plan-0.2.0.schema.json) — added/removed/changed properties, $defs, required lists, enums, defaults and conditional (allOf/if/then) rules, with BREAKING-change classification (newly required, removed, narrowed). Use when asked to compare/diff schema files or schema versions, check schema backward/forward compatibility, review a schema version bump, or summarize what changed between business-plan schema versions.
license: MIT
metadata:
  invocation: /skill:json-schema-diff
---

# JSON schema diff (*.schema.json)

Invocation: `/skill:json-schema-diff [files...]`

This skill enables semantic comparison of several JSON schema files in this
repository (typically `template/business-plan-<version>.schema.json`).
`SPEC.md` is the single source of truth of this repository (see `AGENTS.md`);
per RD-0 the JSON schema is human-managed, so schema version changes should
always be reviewed — this skill provides the tooling for that review.

## Tooling

`scripts/schema_diff.py` — stdlib-only Python script, no dependencies:

```
python3 scripts/schema_diff.py [--json] FILE1.schema.json FILE2.schema.json [FILE3.schema.json ...]
```

- Files are diffed pairwise in the given order (oldest first), so three or
  more versions can be compared in one invocation (1→2, 2→3, …).
- Paths use JSON Pointer style (`$.properties.meta.plan-type`).
- Order-insensitive comparison for `required` and `enum` (array order is
  irrelevant for these keywords); everything else compares structurally, so
  key reordering in the JSON file does not produce noise.

## Change classification

The script classifies and reports:

| Kind | Meaning | Breaking? |
|------|---------|-----------|
| `required-added` | entries newly added to a `required` list | ⚠ yes |
| `removed` | property/keyword removed | ⚠ yes |
| `enum-narrowed` | enum values removed | ⚠ yes |
| `type-changed` | value type changed (incl. union type narrowing) | ⚠ yes |
| `added` | new property/keyword | no |
| `required-removed` | entries removed from a `required` list (now optional) | no |
| `enum-widened` | entries added to an `enum` | no |
| `changed` | any other value change (descriptions, defaults, rules) | no |

Exit codes: `0` = no breaking changes, `1` = at least one breaking change,
`2` = usage error. `--json` emits a machine-readable report and always exits
`0`.

## Workflow

1. Identify the schema files to compare (e.g. `ls template/*.schema.json`),
   ordered oldest → newest.
2. Run the script (resolve relative to this skill directory):
   `python3 scripts/schema_diff.py template/business-plan-0.1.0.schema.json template/business-plan-0.2.0.schema.json`
3. Interpret the report for the user:
   - Breaking changes affect existing data files and the template
     (`lib.typ` reads the same keys) — after a schema change, re-validate all
     example data files against the new schema
     (`jsonschema --instance template/data_*.json template/business-plan-<new>.schema.json`).
   - Per SPEC.md RD-0/RD-7/RD-8, enum and required-set changes need explicit
     user confirmation — point out which reported changes fall under these
     rules.
   - If SPEC.md or TRACEABILITY.md must follow (new/renamed requirements or
     artifacts), delegate to the skill
     `typst-template-spec-traceability` and, for consistency checking, to
     `typst-template-spec-consistency`.
4. Report a concise table: change, path, classification (breaking /
   non-breaking), and whether user confirmation is required by SPEC.md.
