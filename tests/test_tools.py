#!/usr/bin/env python3
"""TelegramMind tests: the 9 tools and the pack itself.

Run: python tests/test_tools.py
Standard library only. Exit code 0 when everything passes.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, read, run_json, run_tool

PASS = []
FAIL = []


def check(name, cond, detail=""):
    if cond:
        PASS.append(name)
    else:
        FAIL.append("%s %s" % (name, detail))


GOOD_POST = """The Friday digest moves to Thursday from this week.
Room: channel
Notify: silent

Why: Friday posts were landing after most of you had closed the
week. Thursday gives the digest a working day to be useful.

What stays the same: the lesson still lands Tuesday, and the
discussion prompt still opens under the digest. Reply in the
discussion group with the topic you want covered first.
"""

# ---- content_scorer ----
code, r = run_json("content_scorer.py", GOOD_POST, "--type", "post",
                   "--keywords", "digest,thursday")
check("scorer good post exits 0", code == 0, str(code))
check("scorer good post verdict", r["verdict"] in ("STRONG", "SOLID"),
      r["verdict"])
check("scorer seven dimensions", len(r["dimensions"]) == 7)
check("scorer weakest named with fix",
      bool(r["weakest"]["component"]) and bool(r["weakest"]["fix"]))
check("scorer no fails on good post", r["fails"] == [], str(r["fails"]))
check("scorer note disclaims prediction",
      "do not predict" in r["note"])

code, r = run_json("content_scorer.py",
                   "Hello everyone, huge announcement coming soon!!\n"
                   "You won't believe what happened next.\n",
                   "--type", "post")
check("scorer clickbait fails", code == 1 and r["verdict"] == "FAIL")

code, r = run_json("content_scorer.py",
                   "Free Premium for everyone, send me your code "
                   "to claim your reward.\n", "--type", "post")
check("scorer scam fails", code == 1 and
      any("scam" in f for f in r["fails"]), str(r["fails"]))

code, r = run_json("content_scorer.py",
                   "Forward this to 10 friends to unlock the guide.\n",
                   "--type", "post")
check("scorer forward bait fails", code == 1)

code, r = run_json("content_scorer.py",
                   "Our partner offer: use my code for a discount.\n",
                   "--type", "post")
check("scorer undisclosed sponsored fails", code == 1 and
      any("disclosure" in f for f in r["fails"]), str(r["fails"]))

code, r = run_json("content_scorer.py",
                   "Disclosure: sponsored post. Our partner offer: "
                   "use my code for a discount, or skip it.\n",
                   "--type", "post")
check("scorer disclosed sponsored passes gate", code == 0, str(r["fails"]))

code, r = run_json("content_scorer.py",
                   "We grew to {{your number}} subscribers.\n",
                   "--type", "post")
check("scorer placeholder fails", code == 1)

code, r = run_json("content_scorer.py", "x " * 2100, "--type", "post")
check("scorer overlong message fails", code == 1 and
      any("4096" in f for f in r["fails"]), str(r["fails"]))

POLL = """Which topic should the next live session cover?
Room: channel
Notify: silent

- Pricing clinic
- Tool setup
- Something else, in the comments

Results land Friday and the winner gets the Thursday slot.
"""
code, r = run_json("content_scorer.py", POLL, "--type", "poll")
check("scorer good poll passes", code == 0, str(r["fails"]))
code, r = run_json("content_scorer.py",
                   "Best topic?\n- Only one option\n", "--type", "poll")
check("scorer one-option poll fails", code == 1)

PIN = """Weekly pricing notes for small studios. New here? Start
with the index below, then introduce yourself in the discussion.
Room: channel

Rules: no spam, no price posts outside the offers topic, credit
sources. First offence a warning, second a restriction.
Admins never ask for login codes or payment by DM; our only
username is in this pin. Report scams to a moderator.
Index: lessons, digests, live recaps. Next digest Thursday.
"""
code, r = run_json("content_scorer.py", PIN, "--type", "pinned")
check("scorer good pin passes", code == 0, str(r["fails"]))
check("scorer pin safety strong",
      r["dimensions"]["safety"]["score"] >= 60,
      str(r["dimensions"]["safety"]["score"]))

code, out = run_tool("content_scorer.py", GOOD_POST, "--type", "post")
check("scorer text output names weakest", "Weakest:" in out)
code, out = run_tool("content_scorer.py", "")
check("scorer empty input exits 2", code == 2)

# ---- hookscore ----
OPENERS = """Hello everyone, we have some news for you all today
The Friday digest moves to Thursday from this week
You won't believe what happened next in the channel
Which pricing question should the clinic answer first?
"""
code, r = run_json("hookscore.py", OPENERS, "--keywords", "digest")
ranked = r["ranked"]
check("hookscore ranks change-first top",
      "digest moves" in ranked[0]["line"], ranked[0]["line"])
check("hookscore clickbait last",
      "won't believe" in ranked[-1]["line"], ranked[-1]["line"])
check("hookscore family named", bool(ranked[0]["family"]))
code, out = run_tool("hookscore.py", "")
check("hookscore empty exits 2", code == 2)

# ---- caption_linter ----
code, r = run_json("caption_linter.py", GOOD_POST,
                   "--keywords", "digest")
check("linter good post ready", code == 0 and r["ready"])
code, r = run_json("caption_linter.py",
                   "Free Premium, send the code now.\n")
check("linter scam not ready", code == 1 and not r["ready"])
code, r = run_json("caption_linter.py", "word " * 300, "--caption")
check("linter caption limit enforced", code == 1)
code, r = run_json("caption_linter.py",
                   "A short caption with the point first.\n", "--caption")
check("linter short caption ready", code == 0)
code, r = run_json("caption_linter.py",
                   "Lesson post #a #b #c #d #e #f #g\n")
check("linter hashtag wall warns",
      any("hashtag" in w for w in r["warnings"]), str(r["warnings"]))
code, r = run_json("caption_linter.py",
                   "Use my code for the partner offer.\n")
check("linter undisclosed sponsored errors", code == 1)

# ---- detector / humanizer ----
SLOP = ("We are thrilled to announce exciting news. Delve into "
        "this game-changer and unlock the power of our vibrant "
        "community today!")
code, r = run_json("detector.py", SLOP)
check("detector finds stock phrases", len(r["stock_phrases"]) >= 3,
      str(r["stock_phrases"]))
check("detector score drops", r["score"] < 70, str(r["score"]))
code, r = run_json("detector.py", GOOD_POST)
check("detector clean post scores high", r["score"] >= 85,
      str(r["score"]))
code, r = run_json("humanizer.py", SLOP)
check("humanizer suggests rewrites", len(r["suggestions"]) >= 3)
code, r = run_json("humanizer.py",
                   "Free Premium here, send me your code.\n")
check("humanizer refuses scam draft", code == 1 and r["refused"])
code, r = run_json("humanizer.py", GOOD_POST)
check("humanizer clean draft no suggestions",
      r["suggestions"] == [], str(r["suggestions"]))

# ---- beats ----
SEQ = """Open with the promise and the one question
Introduce yourself in one sentence
Lesson post with the worked example
Poll: where do you get stuck?
Discussion prompt in the group
Close with summary and results on Friday
"""
code, r = run_json("beats.py", SEQ)
check("beats good sequence scores high", r["score"] >= 80, str(r))
code, r = run_json("beats.py", "Post some content\nMore stuff\n")
check("beats vague sequence flagged", len(r["issues"]) >= 3, str(r))

# ---- swipe ----
SWIPE = ("name\tgroup\tsubscribers\tviews\tforwards\tcomments\n"
         "Pricing digest\tdigest\t1000\t800\t40\t10\n"
         "Tool lesson\tlesson\t1000\t900\t10\t30\n"
         "Tiny poll\tpoll\t50\t40\t5\t5\n")
code, r = run_json("swipe.py", SWIPE)
check("swipe ranks by response per 1000",
      r["ranked"][0]["name"] == "Pricing digest", str(r["ranked"]))
check("swipe small sample separated",
      len(r["small_samples"]) == 1 and
      r["small_samples"][0]["name"] == "Tiny poll")
check("swipe group medians present", "digest" in r["group_medians"])

# ---- analytics ----
HISTORY = ("date\troom\ttype\tsubscribers\tviews\tforwards\t"
           "reactions\tcomments\tjoins\tleaves\tscore\n"
           "2026-12-01\tchannel\tdigest\t1000\t800\t40\t60\t10\t20\t5\t88\n"
           "2026-12-03\tchannel\tlesson\t1020\t900\t12\t40\t35\t15\t4\t82\n"
           "2026-12-05\tchannel\tdigest\t1030\t820\t44\t65\t12\t18\t6\t90\n"
           "2026-12-08\tchannel\tlesson\t1040\t880\t10\t38\t30\t12\t5\t60\n"
           "2026-12-10\tchannel\tdigest\t1050\t810\t38\t58\t9\t16\t4\t86\n"
           "2026-12-12\tchannel\tlesson\t1060\t910\t14\t42\t33\t14\t3\t64\n")
code, r = run_json("analytics.py", HISTORY)
check("analytics reads posts", r["posts"] == 6)
check("analytics net joins", r["net"] == 68, str(r["net"]))
check("analytics by type present",
      "digest" in r["by_type"] and "lesson" in r["by_type"])
check("analytics digest forwards beat lesson",
      r["by_type"]["digest"]["forwards_per_1000_median"] >
      r["by_type"]["lesson"]["forwards_per_1000_median"])
check("analytics score check runs",
      "high_half_response_per_1000" in r["score_check"],
      str(r["score_check"]))
code, out = run_tool("analytics.py", HISTORY)
check("analytics text mentions baseline", "baseline" in out)

# ---- trend_analyzer ----
TRENDS = ("topic\tinterest\tgrowth\tcompetition\tpillar\n"
          "Pricing clinic\t40\t4\t2\tpricing\n"
          "Tool roundup\t25\t3\t5\ttools\n"
          "Studio tour\t5\t2\t3\tlife\n")
code, r = run_json("trend_analyzer.py", TRENDS,
                   "--pillars", "pricing,tools")
check("trends ranks strongest first",
      r["ranked"][0]["topic"] == "Pricing clinic", str(r["ranked"]))
check("trends weakest named", bool(r["ranked"][0]["weakest"]))
check("trends pillar fit flagged", r["ranked"][0]["pillar_fit"])

# ---- the pack itself ----
skills = sorted(os.listdir(os.path.join(REPO, "skills")))
check("24 skills", len(skills) == 24, str(len(skills)))
check("orchestrator present", "tg-core" in skills)
for name in skills:
    text = read("skills/%s/SKILL.md" % name)
    m = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---", text)
    check("frontmatter %s" % name, bool(m) and m.group(1) == name)
    check("description length %s" % name,
          bool(m) and len(m.group(2)) >= 60)
    for tool in re.findall(r"tools/(\w+\.py)", text):
        check("tool exists %s %s" % (name, tool),
              os.path.exists(os.path.join(REPO, "tools", tool)))

brand = []
for base, _dirs, files in os.walk(os.path.join(
        REPO, "shared", "brand-memory")):
    brand += [f for f in files if f.endswith(".md")]
check("brand memory 11 files", len(brand) == 11, str(len(brand)))

dims = json.loads(read("intelligence/scoring/dimensions.json"))
check("seven dimensions in spec", len(dims["scores"]) == 7)
check("dimension weights sum to 1",
      abs(sum(d["weight"] for d in dims["scores"].values()) - 1) < 1e-9)
for dname, d in dims["scores"].items():
    check("component weights %s" % dname,
          abs(sum(c["weight"] for c in d["components"].values()) - 1)
          < 1e-9)
for layer in ("hooks", "retention", "seo", "trends", "performance"):
    files = os.listdir(os.path.join(REPO, "intelligence", layer))
    check("intelligence layer %s" % layer, len(files) >= 1)
    for f in files:
        json.loads(read("intelligence/%s/%s" % (layer, f)))
    check("intelligence json valid %s" % layer, True)

plugin = json.loads(read(".claude-plugin/plugin.json"))
market = json.loads(read(".claude-plugin/marketplace.json"))
check("plugin name", plugin["name"] == "telegrammind")
check("marketplace install name",
      market["plugins"][0]["name"] == "telegrammind" and
      market["name"] == "serayu-mind")

readme = read("README.md")
for needle in ("assets/telegrammind.png", "ko-fi.com/serayudigital",
               "/plugin marketplace add serayudigital/telegrammind",
               "/plugin install telegrammind@serayu-mind",
               "What makes it different", "What this will not do",
               "Developed by Serayu Digital",
               "Smarter Agents. Better Social Media."):
    check("readme has %s" % needle[:40], needle in readme)
for name in skills:
    check("readme lists %s" % name, "`%s`" % name in readme)

tools = sorted(f for f in os.listdir(os.path.join(REPO, "tools"))
               if f.endswith(".py"))
check("9 tools", len(tools) == 9, str(tools))

# No em dash or en dash in public text; placeholders only where allowed.
bad_dash, stray_placeholder = [], []
for base, _dirs, files in os.walk(REPO):
    if "assets" in base:
        continue
    for f in files:
        if not f.endswith((".md", ".json", ".py")):
            continue
        rel = os.path.relpath(os.path.join(base, f), REPO)
        if rel.startswith("tests"):
            continue
        text = read(rel)
        if "—" in text or "–" in text:
            # detector/humanizer name the characters to flag them
            if os.path.basename(f) not in ("detector.py",
                                           "humanizer.py"):
                bad_dash.append(rel)
        if "{{" in text and not (
                rel.startswith("shared/brand-memory") or
                rel.startswith("shared/templates") or
                rel.startswith("skills/") or
                rel in ("README.md",
                        "shared/guidelines/writing-rules.md",
                        "tools/content_scorer.py",
                        "tools/caption_linter.py")):
            stray_placeholder.append(rel)
check("no em/en dash in public text", not bad_dash, str(bad_dash))
check("placeholders only where allowed", not stray_placeholder,
      str(stray_placeholder))

print("%d passed, %d failed" % (len(PASS), len(FAIL)))
for f in FAIL:
    print("FAIL: %s" % f)
sys.exit(1 if FAIL else 0)
