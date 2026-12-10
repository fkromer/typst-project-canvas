#!/usr/bin/env python3
"""Semantic diff for JSON schema files (*.schema.json).

Compares two or more JSON schema files pairwise (consecutive pairs) and
reports structural changes: added/removed/changed properties, $defs,
required lists, enums, defaults, descriptions and conditional rules
(allOf/if/then). Changes are classified as BREAKING or non-breaking where
decidable (e.g. a newly required property or a removed property is
breaking; an added optional property is not).

Usage:
    schema_diff.py [--json] FILE.schema.json [FILE.schema.json ...]

With more than two files, each consecutive pair (older, newer) is diffed
in the given order.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Keyword ordering for a stable report.
KEYWORD_ORDER = [
    "$id", "$schema", "title", "description", "type", "format", "default",
    "enum", "const", "properties", "required", "additionalProperties",
    "patternProperties", "minProperties", "maxProperties", "minItems",
    "maxItems", "items", "prefixItems", "allOf", "anyOf", "oneOf", "not",
    "if", "then", "else", "$defs", "$ref",
]

BREAKING_KINDS = {"required-added", "removed", "enum-narrowed", "type-changed"}


def load(path: str) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def keyword_sort_key(item):
    key = item[0]
    try:
        return (KEYWORD_ORDER.index(key), key)
    except ValueError:
        return (len(KEYWORD_ORDER), key)


def list_delta(old: list, new: list) -> tuple[list, list]:
    """Entries only in old, entries only in new (order-preserving, stable)."""
    removed = [x for x in old if x not in new]
    added = [x for x in new if x not in old]
    return removed, added


def diff(a, b, path="$"):
    """Yield (path, kind, old, new) tuples describing the change."""
    if isinstance(a, dict) and isinstance(b, dict):
        for key in sorted(set(a) | set(b)):
            if key not in a:
                yield (f"{path}.{key}", "added", None, b[key])
            elif key not in b:
                yield (f"{path}.{key}", "removed", a[key], None)
            else:
                yield from diff(a[key], b[key], f"{path}.{key}")
        return
    if isinstance(a, list) and isinstance(b, list):
        if a == b:
            return
        # Order-insensitive handling for schema keywords where order is
        # irrelevant (required, enum, examples).
        leaf = path.rsplit(".", 1)[-1]
        if leaf in ("required", "enum", "examples"):
            removed, added = list_delta(a, b)
            if removed:
                yield (path, "required-removed" if leaf == "required" else "enum-narrowed",
                       removed, None)
            if added:
                yield (path, "required-added" if leaf == "required" else "enum-widened",
                       None, added)
            return
        yield (path, "changed", a, b)
        return
    if a != b:
        # Type changes (e.g. ["number", "string"] -> "number") are narrowing.
        old_t, new_t = type_of(a), type_of(b)
        if old_t is not None and new_t is not None and old_t != new_t:
            yield (path, "type-changed", a, b)
        else:
            yield (path, "changed", a, b)


def type_of(value):
    """Schema-level type label of a JSON value, or None if not a type change."""
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return None


def is_breaking(kind: str) -> bool:
    return kind in BREAKING_KINDS


def render_value(value, limit: int = 120) -> str:
    text = json.dumps(value, ensure_ascii=False)
    if len(text) > limit:
        text = text[: limit - 1] + "…"
    return text


def report_pair(old_path: str, new_path: str, out_json: bool = False) -> list:
    old, new = load(old_path), load(new_path)
    changes = list(diff(old, new))
    entry = {
        "old": old_path,
        "new": new_path,
        "changes": [
            {"path": p, "kind": k, "old": o, "new": n, "breaking": is_breaking(k)}
            for p, k, o, n in changes
        ],
    }
    if out_json:
        return [entry]

    old_id = old.get("$id", old.get("title", old_path))
    new_id = new.get("$id", new.get("title", new_path))
    print(f"\n=== {old_path}  →  {new_path} ===")
    if old_id != new_id:
        print(f"  identity: {render_value(old_id)} → {render_value(new_id)}")
    if not changes:
        print("  no differences")
        return [entry]

    breaking = [c for c in changes if is_breaking(c[1])]
    if breaking:
        print(f"  ⚠ BREAKING changes: {len(breaking)}")
        for p, k, o, n in breaking:
            if k == "required-added":
                print(f"    - now REQUIRED:  {p}: {render_value(n)}")
            elif k == "removed":
                print(f"    - removed:       {p} (was {render_value(o)})")
            elif k == "enum-narrowed":
                print(f"    - enum narrowed: {p}: removed {render_value(o)}")
            elif k == "type-changed":
                print(f"    - type changed:  {p}: {type_of(o)} → {type_of(n)}"
                      f"  ({render_value(o)} → {render_value(n)})")
    regular = [c for c in changes if not is_breaking(c[1])]
    if regular:
        print(f"  non-breaking / informational changes: {len(regular)}")
        for p, k, o, n in regular:
            if k == "added":
                print(f"    + added:   {p} = {render_value(n)}")
            elif k == "required-removed":
                print(f"    + optional now: {p}: no longer required {render_value(o)}")
            elif k == "enum-widened":
                print(f"    + enum widened: {p}: added {render_value(n)}")
            else:  # changed
                print(f"    ~ changed: {p}: {render_value(o)} → {render_value(n)}")
    return [entry]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+", help="two or more *.schema.json files, oldest first")
    ap.add_argument("--json", action="store_true", help="emit machine-readable JSON report")
    args = ap.parse_args()

    if len(args.files) < 2:
        ap.error("provide at least two schema files to diff")
        return 2

    entries = []
    for old, new in zip(args.files, args.files[1:]):
        entries += report_pair(old, new, out_json=args.json)

    if args.json:
        print(json.dumps(entries, ensure_ascii=False, indent=2))
        return 0

    # Exit code 1 signals at least one breaking change (useful in CI).
    breaking = any(c["breaking"] for e in entries for c in e["changes"])
    if breaking:
        print("\nRESULT: breaking change(s) detected")
        return 1
    print("\nRESULT: no breaking changes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
