<p align="center">
  <img src="assets/telegrammind.png" alt="TelegramMind - Telegram intelligence &amp; agent skills" width="100%">
</p>

# TelegramMind

**Telegram intelligence & agent skills.**

A Telegram toolkit that scores what it produces. Not a generator
that hands you a channel post - a set of skills that hand you a
draft, the scores that say where it is weak, and the one thing
to fix next. Built for hosts of two rooms: the channel, where
subscribers decide in a notification preview, and the group,
where members talk under rules somebody actually enforces.
Rhythm kept, pins that orient, polls that close their loop,
forwards that keep their credit, and sound notifications
treated as the trust they spend.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold who runs the channel,
who subscribes, what the rhythm promises, what stays free, what
may never be claimed, when a post may carry sound, and what your
best posts and rituals looked like.

Every skill reads them. The result is that no skill ever asks
"whose channel is this?" twice, and a post, a pin and a rules
message sound like the same host. Prices and perks live in one
file, so an offer is never stated from memory.

### The Intelligence Layer

Work is scored on **7 independent dimensions** - Broadcast,
Structure, Participation, Safety, Trust, Brand, Conversion -
each broken into weighted components. Broadcast and Trust are
this platform's disciplines: a first line that survives the
notification preview, and attribution and disclosure that
survive the forward. A scam pattern, forward bait, or
undisclosed sponsored content fails validation outright; it is
not averaged away.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what a first line must carry in a
preview, why subscribers stay unmuted, how a description tells
the truth, which signals a team can observe by hand, and how to
read channel numbers without inventing benchmarks.

### It reads your own numbers back

3 tools take the tables you fill in by hand and give them back as
a decision. `analytics.py` reads your history - room, type,
subscribers, views, forwards, comments, joins, leaves - and
answers which post types earn forwards, which earn comments,
and whether higher draft scores actually paid off **for you**.
`swipe.py` ranks collected posts, topics and rituals by response
per 1,000 subscribers, with medians and small samples named as
small. `trend_analyzer.py` ranks the topics you collected
against interest, growth, competition and pillar fit.

None has a benchmark in it, because there is no published
benchmark for a healthy channel in your niche. They compare your
rows to each other and tell you when the sample is too small to
conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a draft -
including a scam pattern, forward bait, or undisclosed
sponsored content.

---

## Install

```bash
/plugin marketplace add serayudigital/telegrammind
/plugin install telegrammind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/telegrammind
```

Then set up your brand memory - ten minutes, and it is the
difference between drafts you post and drafts you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `tg-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `tg-post` | Write channel posts that survive the notification preview: one idea, a first line that carries the news, and a rhythm subscribers can trust. Use for announcements, digests, lessons and updates in a broadcast channel. |
| `tg-pinned` | Design the pinned message as the front door: what this channel or group is, who it serves, where to start, and the rules that are actually enforced. Use when newcomers land and leave, or when the pin still describes last year. |
| `tg-poll` | Write polls and quizzes that teach you something: one clear question, options members can actually choose between, and a follow-up that closes the loop. Use before decisions members will feel. |
| `tg-story` | Plan Telegram Stories with a job: behind the scenes, reminders and faces, without turning the channel into a second feed. Use when Stories exist but say nothing the posts do not. |
| `tg-forward` | Curate and forward with attribution: what to pass on, how to credit the source, and the sentence that says why it belongs in your channel. Use for digests, reposts and community spotlights. |
| `tg-repurpose` | Turn one strong piece into channel posts, a poll, a discussion prompt and a pinned index entry without repeating yourself. Use when good material dies after one post. |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `tg-channel` | Design a broadcast channel: promise, rhythm, silent-versus-sound policy and the discussion link, sized to the hours you actually have. Use when starting a channel or when posting has become erratic. |
| `tg-group` | Design groups and supergroups with topics: room structure, permissions, slow mode and the welcome path, matched to how members actually talk. Use when one stream drowns every conversation. |
| `tg-plan` | Build a channel and group plan sized to real operator hours: rhythm, rituals, growth and offers in the right order. Use quarterly or when activity feels busy but hollow. |
| `tg-research` | Learn what subscribers and members need from material you collect yourself: repeated questions, poll results, discussion threads and exit reasons. Use before building topics, bots or offers. |
| `tg-growth` | Grow subscribers and members honestly: invite links, cross-promotion with peers, and being findable where your people already are. Use when the rhythm is reliable and the house is ready for guests. |

### Engagement

| Skill | What it does |
| --- | --- |
| `tg-discussion` | Host the discussion group linked to your channel: comment prompts, thread hygiene and closing loops so posts become conversations. Use when comments are silent or hostile. |
| `tg-moderation` | Moderate groups like a host: rules that are enforced, anti-spam settings, warnings, appeals and moderator wellbeing. Use to set policy before the first incident, not during it. |
| `tg-ritual` | Design recurring rituals members build habits around: weekly prompts, show-and-tell, digest days and live sessions on a promised cadence. Use when activity depends on the admin posting first. |
| `tg-live` | Plan voice chats and live sessions people show up to: topic promise, run-of-show, questions and the recap post. Use before announcing a live session. |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `tg-human` | The AI-fingerprint pass for Telegram text: channel posts, pins and rules written like a person subscribers recognise. Use on any draft that sounds like a press release in a chat app. |
| `tg-profile` | Audit the public face: channel and group name, photo, description, username and the first posts a visitor sees. Use before a growth push or partner cross-promotion. |
| `tg-bot` | Design bot help and Mini Apps honestly: welcome flows, menus, moderation assists and the human who owns every automated action. Use before adding another bot. |
| `tg-safety` | Protect the channel, group and members: scams, impersonation, account security, phone-number privacy and incident response. Use before a growth push and after any incident. |
| `tg-audit` | Audit the whole presence from your own numbers and eyes: rhythm, pin, topics, moderation load and dead weight. Use quarterly or when growth stalls. |
| `tg-analytics` | Read channel statistics and your own counts back as decisions: views, forwards, reactions, comments, joins and leaves per post type. Use monthly or after a campaign. |
| `tg-experiment` | Design one-variable experiments judged on your own baseline: posting time, first-line style, poll placement, silent versus sound. Use when the team argues from taste. |
| `tg-offer` | Plan paid channels, member offers and sponsored posts honestly: what members get, what stays free, and disclosure that travels with the forward. Use before charging anyone or accepting a sponsor. |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type post --keywords "digest,thursday"

# first lines, ranked for the notification preview
python3 tools/hookscore.py openers.txt --keywords "digest friday"

# the draft checks: length, bait, disclosure, preview
python3 tools/caption_linter.py draft.txt --keywords "digest friday"
python3 tools/caption_linter.py caption.txt --caption

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# pinned onboarding, ritual and live run-of-show checks
python3 tools/beats.py sequence.txt

# collected posts and topics, ranked per 1,000 subscribers
python3 tools/swipe.py captured.tsv

# your own history, read back
python3 tools/analytics.py history.tsv

# the topics you collected, ranked
python3 tools/trend_analyzer.py trends.tsv --pillars "pricing,tools"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim, a scam
pattern, forward bait, a clickbait first line, a message over
the length limit, a poll without options, or sponsored content
without disclosure. That makes it usable as a gate, not just a
report.

---

## Tests

```bash
python tests/test_tools.py
```

Tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the
standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists with
  weights: they are good at killing weak posts and pins, and
  they cannot tell you which of two good rituals wins. Nothing
  that reads text can, because that is decided by subscribers
  and the hosts they trust.
- **It does not fabricate.** No invented subscriber counts,
  views, prices or credentials under your name. Not even as a
  placeholder that looks plausible. If a number is needed and
  you did not supply it, the draft ships with `{{your number}}`
  in it and a flag.
- **It does not scrape Telegram.** No scraping, no automation,
  no access to private chats. The research skills work from
  questions, counts and notes you collect yourself, with member
  consent where needed.
- **It does not post, forward, pin or moderate.** It produces
  drafts, plans and scores. You act under your own accounts.
- **It does not buy subscribers.** No bought joins, no forward
  chains, no invite spam in other people's groups. Growth here
  means the right subscribers finding a rhythm that is kept.
- **It does not promise a result.** It measures, and it tells you
  what it measured.

---

## Repository layout

```
serayudigital/telegrammind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + tg-core as the orchestrator
│   ├── tg-core/                 the orchestrator
│   ├── tg-post/     tg-pinned/   tg-poll/    tg-channel/
│   ├── tg-group/    tg-discussion/ tg-moderation/ tg-bot/
│   ├── tg-audit/    tg-analytics/ tg-safety/  tg-profile/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              platform facts and writing rules
│   ├── knowledge/               first lines, profile rubric, slop lexicon
│   ├── templates/               brief, first-line bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Social Media.
