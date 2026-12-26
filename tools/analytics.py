#!/usr/bin/env python3
"""Read your own Telegram history back as a decision.

Input: a TSV or CSV table filled in by hand from channel statistics
and your own counts. Columns recognised: date, room (or channel),
type, subscribers (or members), views, forwards, reactions,
comments, joins, leaves, score (optional draft score). Output:
views, forwards and comments per 1,000 subscribers by room and by
type, medians, join and leave balance, whether higher draft scores
paid off for you, and small-sample warnings. No benchmark is built
in, because none is published for your niche.

Usage:
    python3 tools/analytics.py history.tsv
    python3 tools/analytics.py history.tsv --json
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
                        return None
            return None

        rows.append({
            "date": row.get("date", ""),
            "room": row.get("room") or row.get("channel") or "(no room)",
            "type": row.get("type", "post"),
            "subscribers": num("subscribers", "members") or 0.0,
            "views": num("views") or 0.0,
            "forwards": num("forwards") or 0.0,
            "reactions": num("reactions") or 0.0,
            "comments": num("comments") or 0.0,
            "joins": num("joins") or 0.0,
            "leaves": num("leaves") or 0.0,
            "score": num("score"),
        })
    return rows


def per_1000(row, key):
    if row["subscribers"] <= 0:
        return None
    return row[key] / row["subscribers"] * 1000


def summarise(rows, key):
    groups = {}
    for r in rows:
        groups.setdefault(r[key], []).append(r)
    out = {}
    for name, rs in groups.items():
        entry = {"posts": len(rs)}
        for metric in ("views", "forwards", "comments", "reactions"):
            rates = [per_1000(r, metric) for r in rs]
            rates = [x for x in rates if x is not None]
            entry[metric + "_per_1000_median"] = \
                round(statistics.median(rates), 2) if rates else None
        entry["joins"] = sum(r["joins"] for r in rs)
        entry["leaves"] = sum(r["leaves"] for r in rs)
        entry["net"] = entry["joins"] - entry["leaves"]
        entry["small_sample"] = len(rs) < 4
        out[name] = entry
    return out


def score_check(rows):
    scored = [r for r in rows if r["score"] is not None
              and per_1000(r, "forwards") is not None]
    if len(scored) < 6:
        return {"posts": len(scored),
                "note": "Too few scored posts to judge whether "
                        "scoring helped; keep recording scores."}
    scored.sort(key=lambda r: r["score"])
    half = len(scored) // 2
    low = [per_1000(r, "forwards") + per_1000(r, "comments")
           for r in scored[:half]]
    high = [per_1000(r, "forwards") + per_1000(r, "comments")
            for r in scored[half:]]
    return {
        "posts": len(scored),
        "low_half_response_per_1000": round(statistics.median(low), 2),
        "high_half_response_per_1000": round(statistics.median(high), 2),
        "note": "Median forwards plus comments per 1,000 subscribers, "
                "lower-scored half against higher-scored half, "
                "for your channel only.",
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="table file, or - for stdin")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.file == "-" else \
        open(args.file, encoding="utf-8").read()
    rows = read_rows(text)
    if not rows:
        print("No rows.", file=sys.stderr)
        return 2
    result = {
        "posts": len(rows),
        "by_room": summarise(rows, "room"),
        "by_type": summarise(rows, "type"),
        "joins": sum(r["joins"] for r in rows),
        "leaves": sum(r["leaves"] for r in rows),
        "score_check": score_check(rows),
        "note": "Compared to your own baseline only. No benchmark "
                "is built in, and small samples are named as small.",
    }
    result["net"] = result["joins"] - result["leaves"]
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Posts read: %d   joins %.0f   leaves %.0f   net %.0f"
              % (result["posts"], result["joins"],
                 result["leaves"], result["net"]))
        for label, groups in (("By type", result["by_type"]),
                              ("By room", result["by_room"])):
            print(label)
            for name, e in groups.items():
                print("  %-18s posts %2d  views/1k %s  fwd/1k %s  "
                      "com/1k %s%s"
                      % (name[:18], e["posts"],
                         e["views_per_1000_median"],
                         e["forwards_per_1000_median"],
                         e["comments_per_1000_median"],
                         "  SMALL SAMPLE" if e["small_sample"] else ""))
        sc = result["score_check"]
        print("Score check: %s" % sc["note"])
        if "high_half_response_per_1000" in sc:
            print("  lower-scored half %.2f, higher-scored half %.2f "
                  "response per 1,000"
                  % (sc["low_half_response_per_1000"],
                     sc["high_half_response_per_1000"]))
        print(result["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
