#!/usr/bin/env python3
"""The seven-dimension score for a Telegram draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: the first line is the post's first line, the one
read in the notification preview. Optional lines "Room: channel",
"Notify: silent" or "Notify: sound because ...", "Link: url",
"Source: @channel" and "Disclosure: ..." are read as those parts;
the rest is the body. Poll drafts list options as "- option" lines.

Scores estimate quality against written criteria. They do not
predict views, growth, or revenue.

Usage:
    python3 tools/content_scorer.py draft.txt --type post --keywords "digest,friday"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["post", "pinned", "poll", "group", "welcome", "bot",
         "profile", "offer", "generic"]
MESSAGE_TYPES = ("post", "pinned", "welcome", "bot", "generic")
MESSAGE_LIMIT = 4096
POLL_QUESTION_LIMIT = 300

FIXES = {
    "preview_line": "Put the change, finding or question in the first line; it is read in the notification preview.",
    "one_idea": "Cut to one idea, or make it a digest with a contents line.",
    "rhythm_fit": "Name the promised slot this lands in, or move it to one.",
    "notification_discipline": "Post silent by default; defend any sound notification in the draft notes.",
    "room_jobs": "Give the channel, group and every topic one job a member can state.",
    "front_door": "Make the pin one screen: promise, boundary, first action, rules, link map, review date.",
    "findability": "Put answers where they can be found again: pin index, topic guides, clear titles.",
    "dead_weight": "Merge, archive or remove quiet topics, stale pins and unused bots.",
    "reply_ease": "Make replying easier than lurking: a specific prompt, a copyable shape.",
    "ritual_strength": "Run one ritual on a promised cadence, hosted visibly.",
    "spotlight": "Feature and credit members by name; admins should not be the only voices.",
    "loop_closing": "Report poll results and explain decisions where members can see them.",
    "rules_enforced": "List only rules you enforce, on a predictable ladder.",
    "scam_defence": "Warn members about fake admins, clones and code requests, by name, in the pin.",
    "least_privilege": "Admins and bots hold only the permissions their job needs.",
    "incident_readiness": "Write the incident script with named roles before it is needed.",
    "attribution": "Keep the source on every forward; move member work only with permission.",
    "disclosure": "Disclose sponsored and affiliate content inside the post, where a forward cannot strip it.",
    "promise_keeping": "Keep rhythm and follow-up promises, or re-announce the change before it slips.",
    "own_numbers": "Use your own counts or flag the figure; never invent credibility.",
    "voice": "Sound like the people in voice.md, not a press release in a chat app.",
    "consistency": "Make name, photo, description, pin and posts tell one story.",
    "recognizability": "Add the detail only this channel would include.",
    "restraint": "Value first; help even when nothing is being sold.",
    "offer_clarity": "Say what is offered, for whom, at what honest price or effort.",
    "free_line": "Keep the free channel and group whole; paid must be additional.",
    "path": "One clear next step, no detours or dark patterns.",
    "support": "Name the support and cancellation paths, staffed by a reachable person.",
}

CLICKBAIT = ("you won't believe", "you wont believe", "this one trick",
             "doctors hate", "mind blown", "shocking", "secret they",
             "what happened next", "wait for it", "huge announcement",
             "big things coming", "don't miss out", "dont miss out")
SCAM = ("free premium", "claim your reward", "double your crypto",
        "send me your code", "send the code", "login code",
        "verify your account here", "you have been selected to win",
        "send me your password", "seed phrase")
BAIT = ("forward this to", "forward to 10", "share with 10",
        "tag 5 friends", "invite 10 friends", "comment to enter",
        "react to enter")
ACTION_WORDS = ("reply", "vote", "bring", "share what", "tell us",
                "ask in", "start in", "introduce", "show us",
                "post your", "join", "check", "read", "pick",
                "choose", "open")
DATE_WORDS = ("monday", "tuesday", "wednesday", "thursday", "friday",
              "saturday", "sunday", "tomorrow", "tonight", "utc",
              "gmt", "wib", "est", "pst", "cet")
CONCRETE = (r"\b(channel|group|topic|topics|pinned|pin|poll|quiz|"
            r"digest|discussion|welcome|rules|admin|moderator|"
            r"ritual|weekly|monthly|friday|monday|index|bot)\b")
DISCLOSURE = ("disclosure", "affiliate", "sponsored", "ad:", "#ad",
              "gifted", "partner post", "paid partnership")
SPONSORED_HINT = ("sponsored", "affiliate link", "use my code",
                  "partner offer", "promo code")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_brand(brand_dir):
    out = {"never": [], "prohibited": []}

    def grab(fname, label, key):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            return
        for line in open(path, encoding="utf-8"):
            if label in line:
                m = re.search(r"`([^`]*)`", line)
                if m and "{{" not in m.group(1):
                    out[key] = [x.strip().lower() for x in
                                m.group(1).split(",") if x.strip()]

    grab("voice.md", "Words I would never say out loud", "never")
    grab("prohibited-claims.md", "Prohibited phrases", "prohibited")
    return out


def parse_draft(text):
    lines = [l.rstrip() for l in text.strip().splitlines()]
    title = lines[0].strip() if lines else ""
    meta = {"room": "", "notify": "", "link": "", "source": "",
            "disclosure": ""}
    body_lines = []
    for line in lines[1:]:
        low = line.lower()
        matched = False
        for key in meta:
            if low.startswith(key + ":"):
                meta[key] = line.split(":", 1)[1].strip()
                matched = True
                break
        if not matched:
            body_lines.append(line)
    return title, "\n".join(body_lines).strip(), meta


def signals(text, title, body, meta, keywords):
    low = text.lower()
    title_low = title.lower()
    body_low = body.lower()
    words = re.findall(r"[A-Za-z']+", text)
    title_words = re.findall(r"[A-Za-z']+", title)
    sentences = [s for s in re.split(r"[.!?]+", body) if s.strip()]
    options = [l for l in body.splitlines()
               if l.strip().startswith(("- ", "* "))]
    notify = meta["notify"].lower()
    return {
        "low": low, "words": len(words),
        "chars": len(text.strip()),
        "title_chars": len(title),
        "title_words": len(title_words),
        "body_chars": len(body),
        "avg_sent": (len(re.findall(r"[A-Za-z']+", body)) /
                     len(sentences)) if sentences else 99,
        "has_number": bool(re.search(r"\d", text)),
        "keyword_title": sum(1 for k in keywords if k and k in title_low),
        "keyword_body": sum(1 for k in keywords if k and k in body_low),
        "keywords_given": len([k for k in keywords if k]),
        "clickbait": any(c in low for c in CLICKBAIT),
        "scam": any(s in low and not (s == "login code"
                                  and "never ask" in low)
                for s in SCAM),
        "bait": any(b in low for b in BAIT),
        "action": sum(1 for a in ACTION_WORDS if a in low),
        "date": any(d in low for d in DATE_WORDS) or
                bool(re.search(r"\d{1,2}:\d{2}", text)),
        "room_named": bool(meta["room"]) or
                      bool(re.search(r"@[a-z0-9_]{4,}", low)),
        "notify_named": bool(meta["notify"]),
        "notify_sound": notify.startswith("sound"),
        "notify_justified": "sound" in notify and "because" in notify,
        "question": "?" in text,
        "concrete": len(re.findall(CONCRETE, low)),
        "url": bool(meta["link"]) or
               bool(re.search(r"https?://|www\.|t\.me/", low)),
        "source_named": bool(meta["source"]) or "via @" in low or
                        "source:" in low or "shared with permission" in low,
        "disclosed": bool(meta["disclosure"]) or
                     any(d in low for d in DISCLOSURE),
        "sponsored_hint": any(h in low for h in SPONSORED_HINT),
        "shouting": bool(re.search(r"\b[A-Z]{4,}\b", title)),
        "firsthand": bool(re.search(r"\b(i|my|we|our)\b", low)),
        "thanks_named": "thank" in low,
        "free_words": "free" in low,
        "price": bool(re.search(r"(\$|£|€|rp\.?)\s?\d", low)),
        "line_breaks": text.count("\n"),
        "options": len(options),
        "hashtags": len(re.findall(r"#\w+", text)),
    }


def component_score(name, sig, dtype):
    s = sig
    if name == "preview_line":
        v = 90 if s["title_words"] <= 14 else 70 if s["title_words"] <= 20 else 45
        if s["keyword_title"]:
            v = min(100, v + 10)
        if s["clickbait"] or s["shouting"]:
            v = min(v, 30)
    elif name == "one_idea":
        v = 90 if s["words"] <= 140 else 70 if s["words"] <= 260 else 50
        if "digest" in s["low"] or "contents" in s["low"]:
            v = min(100, v + 10)
    elif name == "rhythm_fit":
        v = 45 + (30 if s["date"] else 0) + min(25, s["concrete"] * 5)
    elif name == "notification_discipline":
        if s["notify_named"] and not s["notify_sound"]:
            v = 95
        elif s["notify_justified"]:
            v = 80
        elif s["notify_sound"]:
            v = 35
        else:
            v = 55
    elif name == "room_jobs":
        v = 45 + (35 if s["room_named"] else 0) + min(20, s["concrete"] * 4)
    elif name == "front_door":
        v = 40 + min(30, s["action"] * 10) + (15 if s["url"] else 0)
        if "rules" in s["low"]:
            v += 15
    elif name == "findability":
        v = 40 + min(40, s["concrete"] * 7) + (20 if s["url"] else 0)
    elif name == "dead_weight":
        v = 80 if s["words"] <= 220 else 55
    elif name == "reply_ease":
        v = 40 + (30 if s["question"] else 0) + min(30, s["action"] * 10)
        if dtype == "poll" and s["options"] >= 2:
            v = min(100, v + 15)
    elif name == "ritual_strength":
        v = 45 + (30 if s["date"] else 0) + min(25, s["concrete"] * 5)
    elif name == "spotlight":
        v = 50 + (25 if s["thanks_named"] else 0) + \
            (25 if s["source_named"] else 0)
    elif name == "loop_closing":
        v = 45 + (25 if "results" in s["low"] or "follow-up" in s["low"]
                  or "follow up" in s["low"] else 0) + \
            (30 if s["date"] else 0)
    elif name == "rules_enforced":
        v = 65 + (30 if "rules" in s["low"] else 0) + \
            (20 if s["concrete"] >= 3 else 0)
    elif name == "scam_defence":
        v = 65
        if "never ask" in s["low"] or "login code" in s["low"] and \
                "never" in s["low"]:
            v = 90
        elif "scam" in s["low"] or "clone" in s["low"]:
            v = 80
        if s["scam"]:
            v = 5
    elif name == "least_privilege":
        v = 70 + (25 if "permission" in s["low"] or
                  "admin" in s["low"] else 0)
    elif name == "incident_readiness":
        v = 60 + (25 if "report" in s["low"] else 0) + \
            (25 if s["room_named"] else 0)
    elif name == "attribution":
        v = 85 if s["source_named"] else 55
        if "forward" in s["low"] and not s["source_named"]:
            v = 35
    elif name == "disclosure":
        if s["disclosed"]:
            v = 95
        elif s["sponsored_hint"] or dtype == "offer":
            v = 30
        else:
            v = 70
    elif name == "promise_keeping":
        v = 55 + (25 if s["date"] else 0) + \
            (20 if "results" in s["low"] or "recap" in s["low"] else 0)
    elif name == "own_numbers":
        v = 80 if s["has_number"] or s["words"] <= 160 else 60
    elif name == "voice":
        v = 60 + (20 if s["firsthand"] else 0) + \
            (20 if s["avg_sent"] <= 18 else 0)
        if s["clickbait"]:
            v = min(v, 35)
    elif name == "consistency":
        v = 55 + (25 if s["room_named"] else 0) + \
            min(20, s["keyword_body"] * 10)
    elif name == "recognizability":
        v = 45 + min(35, s["concrete"] * 6) + \
            (20 if s["keyword_title"] else 0)
    elif name == "restraint":
        v = 85 if s["hashtags"] <= 3 else 55
        if s["bait"]:
            v = 25
    elif name == "offer_clarity":
        v = (40 if dtype == "offer" else 60) + (30 if s["price"] else 0) + \
            (30 if s["action"] else 0)
    elif name == "free_line":
        v = 90 if s["free_words"] and "stays free" in s["low"] or \
            "stay free" in s["low"] else 65 if s["free_words"] \
            else 45 if dtype == "offer" else 65
    elif name == "path":
        v = 45 + (30 if s["url"] else 0) + min(25, s["action"] * 8)
    elif name == "support":
        v = (45 if dtype == "offer" else 60) + (30 if "support" in s["low"] else 0) + \
            (25 if "cancel" in s["low"] else 0)
    else:
        v = 60
    return max(0, min(100, round(v)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="draft file, or - for stdin")
    ap.add_argument("--type", default="generic", choices=TYPES)
    ap.add_argument("--keywords", default="",
                    help="comma or space separated keywords")
    ap.add_argument("--dims", default=DEFAULT_DIMS)
    ap.add_argument("--brand-dir", default=DEFAULT_BRAND)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    text = read_input(args.file)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    with open(args.dims, encoding="utf-8") as f:
        spec = json.load(f)
    brand = parse_brand(args.brand_dir)
    keywords = [k.strip().lower() for k in
                re.split(r"[,\s]+", args.keywords) if k.strip()]
    title, body, meta = parse_draft(text)
    sig = signals(text, title, body, meta, keywords)
    low = sig["low"]

    fails = []
    if "{{" in text:
        fails.append("unfilled placeholder in draft")
    for phrase in brand["prohibited"]:
        if phrase and phrase in low:
            fails.append("prohibited phrase: %s" % phrase)
    for word in brand["never"]:
        if word and word in low:
            fails.append("word the channel never says: %s" % word)
    if sig["scam"]:
        fails.append("scam pattern in draft")
    if sig["bait"]:
        fails.append("forward or invite bait in draft")
    if sig["clickbait"]:
        fails.append("clickbait first line")
    if args.type in MESSAGE_TYPES and sig["chars"] > MESSAGE_LIMIT:
        fails.append("message over %d characters (%d)"
                     % (MESSAGE_LIMIT, sig["chars"]))
    if args.type == "poll":
        if sig["title_chars"] > POLL_QUESTION_LIMIT:
            fails.append("poll question over %d characters (%d)"
                         % (POLL_QUESTION_LIMIT, sig["title_chars"]))
        if sig["options"] < 2:
            fails.append("poll needs at least two options listed as '- option'")
    if (sig["sponsored_hint"] or args.type == "offer") and \
            not sig["disclosed"]:
        fails.append("sponsored or offer content without disclosure")

    dimensions = {}
    overall = 0.0
    weakest = None
    for dname, d in spec["scores"].items():
        comps = {}
        dscore = 0.0
        for cname, c in d["components"].items():
            v = component_score(cname, sig, args.type)
            comps[cname] = {"label": c["label"], "score": v,
                            "weight": c["weight"]}
            dscore += v * c["weight"]
            if weakest is None or v < weakest[2]:
                weakest = (dname, cname, v)
        dimensions[dname] = {"label": d["label"],
                             "score": round(dscore, 1),
                             "weight": d["weight"],
                             "components": comps}
        overall += dscore * d["weight"]
    overall = round(overall, 1)
    verdict = "WEAK"
    for name, v in sorted(spec["verdicts"].items(),
                          key=lambda kv: -kv[1]["min"]):
        if overall >= v["min"]:
            verdict = name
            break
    if fails:
        verdict = "FAIL"

    result = {
        "type": args.type, "overall": overall, "verdict": verdict,
        "dimensions": dimensions,
        "weakest": {"dimension": weakest[0], "component": weakest[1],
                    "score": weakest[2],
                    "fix": FIXES.get(weakest[1], "Fix the weakest component concretely.")},
        "fails": fails,
        "note": "Scores estimate quality against written criteria. "
                "They do not predict views, growth or revenue.",
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("TelegramMind score (%s): %.1f %s"
              % (args.type, overall, verdict))
        for dname, d in dimensions.items():
            print("  %-28s %5.1f" % (d["label"], d["score"]))
        print("Weakest: %s (%s) %d" % (weakest[1], weakest[0], weakest[2]))
        print("Fix: %s" % result["weakest"]["fix"])
        for f in fails:
            print("FAIL: %s" % f)
        print(result["note"])
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
