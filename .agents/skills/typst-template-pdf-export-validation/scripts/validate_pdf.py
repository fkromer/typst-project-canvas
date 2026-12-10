#!/usr/bin/env python3
"""Validate generated business-plan PDFs against their JSON data files.

Checks (per language):
  1. PDF header/profile markers
  2. meta (title, subtitle, author, date) present
  3. every string value from the JSON appears in the extracted PDF text
  4. every displayed number appears in locale-correct formatting, including
     values computed by the template (sums, saldo, balances, break-even,
     location-matrix totals)
  5. all section headings for the data file's locale appear (parsed from
     lib.typ translation tables); headings of the OTHER language must not
     appear (locale selection sanity)
"""
import json
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]  # repo root (.agents/skills/<name>/scripts/validate_pdf.py)
NBS = {"\u00a0", "\u202f"}


def norm(s: str) -> str:
    # soft hyphens from typst hyphenation, hyphens eaten at line breaks
    # (typst breaks compounds at their real hyphens), and hyphenation breaks
    for ch in ("\u00ad", "\u2010", "-"):
        s = s.replace(ch, "")
    s = s.replace("-\n", "")
    for ch in NBS:
        s = s.replace(ch, " ")
    return re.sub(r"\s+", "", s)


def pdf_text(pdf: Path) -> str:
    return subprocess.run(
        ["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True
    ).stdout


def collect_strings(node, out):
    if isinstance(node, str):
        if node.strip():
            out.append(node.strip())
    elif isinstance(node, list):
        for x in node:
            collect_strings(x, out)
    elif isinstance(node, dict):
        for v in node.values():
            collect_strings(v, out)


def collect_numbers(node, out):
    if isinstance(node, (int, float)) and not isinstance(node, bool):
        out.append(node)
    elif isinstance(node, list):
        for x in node:
            collect_numbers(x, out)
    elif isinstance(node, dict):
        for v in node.values():
            collect_numbers(v, out)


def parse_headings():
    """Extract per-language section-title tables and TOC title from lib.typ."""
    src = (ROOT / "lib.typ").read_text()
    tables = {}
    for name in ("_t-de", "_t-en"):
        m = re.search(
            rf"#let {name} = \((.*?)\n\),?\n\n", src, re.S
        ) or re.search(rf"#let {name} = \((.*?)\n\)\n", src, re.S)
        block = m.group(1)
        sec = re.search(r"sections: \((.*?)\n  \),", block, re.S).group(1)
        toc = re.search(r"toc: \[([^\]]+)\]", block).group(1)
        headings = dict(re.findall(r'"([a-z-]+)": \[([^\]]+)\]', sec))
        lang = name.replace("_t-", "")
        tables[lang] = {"headings": list(headings.values()), "toc": toc}
    return tables


def typst_num_str(x) -> str:
    """Replicate how Typst displays a raw number (weights, ratings)."""
    if isinstance(x, int):
        return str(x)
    return f"{x:g}"


def fmt_number(x, locale: str) -> str:
    """Replicate lib.typ format-number for a locale."""
    lang = locale.split("-")[0]
    if locale in ("de-CH", "de-LI"):
        group, dec = "'", "."
    elif lang == "en":
        group, dec = ",", "."
    elif lang == "de":
        group, dec = ".", ","
    else:
        group, dec = "\u202f", ","
    neg = x < 0
    a = abs(float(x))
    whole = math.floor(a)
    frac = round((a - whole) * 100)
    if frac == 100:  # rounding carried over
        whole += 1
        frac = 0
    s = f"{int(whole):,}".replace(",", group)
    if frac:
        s += dec + f"{frac:02d}"
    return ("-" if neg else "") + s


def fmt_variants(x, locale):
    """Possible displayed forms of a numeric value in the PDF."""
    out = {fmt_number(x, locale)}
    if isinstance(x, float) and x.is_integer():
        out.add(fmt_number(int(x), locale))
    if isinstance(x, int):
        out.add(fmt_number(float(x), locale))
    return out


def row_sums(rows):
    return [sum(v for v in vals if isinstance(v, (int, float))) for _, vals in rows]


def check(pdf_path: Path, data_path: Path, headings, other_headings):
    report = {"errors": [], "warnings": [], "passes": 0}
    pdf = pdf_text(pdf_path)
    npdf = norm(pdf)
    data = json.loads(data_path.read_text())
    locale = data["meta"].get("locale", "de-DE")
    report["locale"] = locale

    # 1. profile markers
    raw = pdf_path.read_bytes()
    if not raw.startswith(b"%PDF"):
        report["errors"].append("not a PDF")
    if b"/StructTreeRoot" in raw:
        report["passes"] += 1
    else:
        report["warnings"].append("no /StructTreeRoot (PDF/UA structure)")

    def present(needle, what):
        if norm(needle) in npdf:
            report["passes"] += 1
        else:
            report["errors"].append(f"MISSING {what}: {needle!r}")

    # 2. meta
    for k in ("title", "subtitle", "date"):
        if k in data["meta"]:
            present(data["meta"][k], f"meta.{k}")
    authors = data["meta"]["author"]
    for a in (authors if isinstance(authors, list) else [authors]):
        present(a, "meta.author")

    # 3. all string values (meta.locale is selector data, not rendered text)
    strings = []
    renderable = {k: v for k, v in data.items() if k != "meta"}
    renderable["meta"] = {k: v for k, v in data["meta"].items() if k != "locale"}
    collect_strings(renderable, strings)
    for s in strings:
        if norm(s) in npdf:
            report["passes"] += 1
            continue
        words = [w for w in (norm(w) for w in s.split()) if len(w) >= 4]

        def word_ok(w):
            if w in npdf:
                return True
            # table cells wrap across lines; pdftotext reorders the fragments,
            # so accept words whose two halves both appear somewhere
            return any(
                w[:i] in npdf and w[i:] in npdf for i in range(3, len(w) - 2)
            )

        if words and all(word_ok(w) for w in words):
            report["passes"] += 1  # line-wrapped prose / reflowed table cell
        else:
            report["errors"].append(f"MISSING text: {s[:80]!r}")

    # 4. numbers: raw values + template-computed values
    numbers = []
    collect_numbers(data, numbers)
    for x in numbers:
        if any(norm(v) in npdf for v in fmt_variants(x, locale)):
            report["passes"] += 1
        else:
            report["errors"].append(f"MISSING number {x} (locale {locale})")

    def check_num(x, what):
        for v in fmt_variants(x, locale):
            if norm(v) in npdf:
                report["passes"] += 1
                return
        report["errors"].append(f"MISSING computed {what}: {fmt_number(x, locale)}")

    if "financing" in data:
        fin = data["financing"]
        if "capital-requirements" in fin:
            total = 0
            for group, items in fin["capital-requirements"].items():
                g = sum(items.values())
                total += g
                check_num(g, f"capital-requirements group '{group}' sum")
            check_num(total, "capital-requirements Gesamtbedarf")
        if "financing-plan" in fin:
            for kind in ("equity", "debt"):
                if kind in fin["financing-plan"]:
                    check_num(
                        sum(fin["financing-plan"][kind].values()),
                        f"financing-plan {kind} sum",
                    )
    if "profitability" in data and "break-even" in data["profitability"]:
        be = data["profitability"]["break-even"]
        margin = be["price-per-unit"] - be["variable-cost-per-unit"]
        if margin > 0:
            qty = math.ceil(be["fixed-costs"] / margin)
            check_num(margin, "break-even contribution margin")
            check_num(qty, "break-even quantity")
            check_num(qty * be["price-per-unit"], "break-even revenue")
    if "liquidity-plan" in data:
        liq = data["liquidity-plan"]
        n = len(liq["months"])
        opening = liq.get("opening-balance", 0)
        e = [(r["label"], r["values"]) for r in liq["einnahmen"]]
        a = [(r["label"], r["values"]) for r in liq["ausgaben"]]
        col = lambda rows, i: sum(
            (rows[j][1][i] for j in range(len(rows))
             if i < len(rows[j][1]) and isinstance(rows[j][1][i], (int, float))),
            0,
        )
        es = [col(e, i) for i in range(n)]
        as_ = [col(a, i) for i in range(n)]
        for label, vals in e + a:
            check_num(
                sum(v for v in vals if isinstance(v, (int, float))),
                f"liquidity row sum '{label}'",
            )
            for i in range(min(n, len(vals))):
                check_num(vals[i], f"liquidity '{label}' month {i+1}")
        for i in range(n):
            check_num(es[i], f"liquidity receipts col {i+1}")
            check_num(as_[i], f"liquidity expenditures col {i+1}")
            check_num(es[i] - as_[i], f"liquidity saldo {i+1}")
            check_num(
                opening + sum(es[: i + 1]) - sum(as_[: i + 1]),
                f"liquidity balance {i+1}",
            )
    if "location" in data and "matrix" in data["location"]:
        facs = data["location"]["matrix"]["factors"]
        nopt = len(data["location"]["matrix"]["options"])
        for f in facs:
            for r in f["ratings"]:
                if not any(norm(typst_num_str(r)) in npdf for _ in [0]):
                    pass  # ratings checked below via raw display
        totals = [sum(f["weight"] * (f["ratings"][j] if j < len(f["ratings"]) else 0)
                      for f in facs) for j in range(nopt)]
        for j, t in enumerate(totals):
            check_num(round(t * 100) / 100, f"location-matrix total option {j+1}")

    # 5. locale-correct headings; other language must be absent
    for h in headings["headings"]:
        if norm(h) in npdf:
            report["passes"] += 1
        else:
            report["errors"].append(f"MISSING heading (locale {locale}): {h!r}")
    if norm(headings["toc"]) in npdf:
        report["passes"] += 1
    else:
        report["errors"].append(f"MISSING toc title: {headings['toc']!r}")
    for h in other_headings:
        if h in headings["headings"]:
            continue  # identical in both languages (e.g. "Executive Summary")
        if norm(h) in npdf:
            report["errors"].append(
                f"WRONG-LOCALE heading found for locale {locale}: {h!r}"
            )
    return report


def main():
    tables = parse_headings()
    pairs = [
        ("template/company_en.pdf", "template/data_company_en.json", "en", "de"),
        ("template/company_de.pdf", "template/data_company_de.json", "de", "en"),
        ("template/freelancer_full-time.pdf", "template/data_freelancer_full-time.json", "de", "en"),
        ("template/freelancer_part-time.pdf", "template/data_freelancer_part-time.json", "de", "en"),
    ]
    failures = 0
    for pdf, js, lang, other in pairs:
        print(f"\n=== {pdf} vs {js} ===")
        r = check(ROOT / pdf, ROOT / js, tables[lang], tables[other]["headings"])
        print(
            f"locale={r['locale']}  checks passed: {r['passes']}  "
            f"errors: {len(r['errors'])}  warnings: {len(r['warnings'])}"
        )
        for e in r["errors"]:
            print(f"  ERROR: {e}")
        for w in r["warnings"]:
            print(f"  warn: {w}")
        failures += len(r["errors"])
    print("\nRESULT:", "PASS" if failures == 0 else f"FAIL ({failures} errors)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
