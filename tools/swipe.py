#!/usr/bin/env python3
"""Rank collected Telegram posts, topics and rituals by response
per 1,000 subscribers or members.

Input: a TSV or CSV table filled in by hand from channel statistics
and your own counts. Columns recognised: name (or title), group
(or type), subscribers (or members), views, forwards, comments.
Rates are forwards and comments per 1,000 subscribers. Rows under
the minimum audience are listed separately as small samples, never
ranked as winners. Group medians are shown so one loud post does
not set the standard.

Usage:
    python3 tools/swipe.py captured.tsv
    python3 tools/swipe.py captured.tsv --min-subscribers 200 --json
"""
import argparse
import csv
import io
import json
import statistics
import sys


def read_rows(text):
    sample = text[:2048]
    dialect = csv.Sniffer().sniff(sample, delimiters="\t,;") \
        if any(c in sample for c in "\t,;") else csv.excel_tab
    reader = csv.DictReader(io.StringIO(text), dialect=dialect)
    rows = []
    for raw in reader:
        row = {(k or "").strip().lower(): (v or "").strip()
               for k, v in raw.items() if k}

        def num(*names):
            for n in names:
                if row.get(n):
                    try:
                        return float(row[n].replace(",", ""))
                    except ValueError:
                        return 0.0
            return 0.0

        rows.append({
            "name": row.get("name") or row.get("title") or "(unnamed)",
            "group": row.get("group") or row.get("type") or "(no group)",
            "subscribers": num("subscribers", "members"),
            "views": num("views"),
            "forwards": num("forwards"),
            "comments": num("comments"),
        })
    return rows


def rate(row, key):
    if row["subscribers"] <= 0:
        return 0.0
    return round(row[key] / row["subscribers"] * 1000, 2)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="table file, or - for stdin")
    ap.add_argument("--min-subscribers", type=float, default=100)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    rows = read_rows(text)
    if not rows:
        print("No rows.", file=sys.stderr)
        return 2
    for r in rows:
        r["forwards_per_1000"] = rate(r, "forwards")
        r["comments_per_1000"] = rate(r, "comments")
        r["views_per_1000"] = rate(r, "views")
        r["response_per_1000"] = round(
            r["forwards_per_1000"] + r["comments_per_1000"], 2)
    ranked = sorted([r for r in rows
                     if r["subscribers"] >= args.min_subscribers],
                    key=lambda r: -r["response_per_1000"])
    small = [r for r in rows if r["subscribers"] < args.min_subscribers]
    groups = {}
    for r in ranked:
        groups.setdefault(r["group"], []).append(r["response_per_1000"])
    medians = {g: round(statistics.median(v), 2)
               for g, v in groups.items() if v}
    result = {"ranked": ranked, "small_samples": small,
              "group_medians": medians,
              "note": "Rates compare your rows to each other. "
                      "Small samples are listed, never ranked."}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for r in ranked:
            print("%-28s %-14s resp/1k %6.2f  fwd/1k %6.2f  "
                  "com/1k %6.2f" % (r["name"][:28], r["group"][:14],
                                     r["response_per_1000"],
                                     r["forwards_per_1000"],
                                     r["comments_per_1000"]))
        for g, m in medians.items():
            print("Median %s: %.2f response per 1,000" % (g, m))
        for r in small:
            print("SMALL SAMPLE (not ranked): %s" % r["name"])
        print(result["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
