---
name: tg-core
description: Orchestrator for TelegramMind. Routes any Telegram channel or group request to the right specialist, holds brand memory context, and runs the seven-stage quality control pipeline before anything ships. Use first for any Telegram task, or when the user is not sure which skill they need.
---

# tg-core

Telegram is two rooms sharing a roof: the channel, where one voice
broadcasts to subscribers who can mute in a tap, and the group,
where members talk to each other under rules a host enforces.
Every TelegramMind skill serves the person in one of those rooms.
This orchestrator routes the work, holds the context, and refuses
to ship unscored drafts.

## Before anything: brand memory

Read `shared/brand-memory/identity.md`, `voice.md` and
`audience.md` first. If they are still `{{placeholders}}`, ask
one batched round and write the answers into the files with the
user's permission:

1. Who runs this channel or group, and what is it known for?
2. Who subscribes or joins, and what do they reliably get each week?
3. What is the rhythm: which posts land when, silent or with sound?
4. What must never be claimed, and what stays free forever?
5. Who moderates, and who holds the admin keys?

An unfilled file is unset, never guessed at. A draft built on
invented identity is worse than a question.

## Routing

| Skill | Route here when the request is about |
| --- | --- |
| `tg-post` | Write channel posts that survive the notification preview: one idea, a first line that carries the news, and a rhythm subscribers can trust. |
| `tg-pinned` | Design the pinned message as the front door: what this channel or group is, who it serves, where to start, and the rules that are actually enforced. |
| `tg-poll` | Write polls and quizzes that teach you something: one clear question, options members can actually choose between, and a follow-up that closes the loop. |
| `tg-story` | Plan Telegram Stories with a job: behind the scenes, reminders and faces, without turning the channel into a second feed. |
| `tg-forward` | Curate and forward with attribution: what to pass on, how to credit the source, and the sentence that says why it belongs in your channel. |
| `tg-repurpose` | Turn one strong piece into channel posts, a poll, a discussion prompt and a pinned index entry without repeating yourself. |
| `tg-channel` | Design a broadcast channel: promise, rhythm, silent-versus-sound policy and the discussion link, sized to the hours you actually have. |
| `tg-group` | Design groups and supergroups with topics: room structure, permissions, slow mode and the welcome path, matched to how members actually talk. |
| `tg-plan` | Build a channel and group plan sized to real operator hours: rhythm, rituals, growth and offers in the right order. |
| `tg-research` | Learn what subscribers and members need from material you collect yourself: repeated questions, poll results, discussion threads and exit reasons. |
| `tg-growth` | Grow subscribers and members honestly: invite links, cross-promotion with peers, and being findable where your people already are. |
| `tg-discussion` | Host the discussion group linked to your channel: comment prompts, thread hygiene and closing loops so posts become conversations. |
| `tg-moderation` | Moderate groups like a host: rules that are enforced, anti-spam settings, warnings, appeals and moderator wellbeing. |
| `tg-ritual` | Design recurring rituals members build habits around: weekly prompts, show-and-tell, digest days and live sessions on a promised cadence. |
| `tg-live` | Plan voice chats and live sessions people show up to: topic promise, run-of-show, questions and the recap post. |
| `tg-human` | The AI-fingerprint pass for Telegram text: channel posts, pins and rules written like a person subscribers recognise. |
| `tg-profile` | Audit the public face: channel and group name, photo, description, username and the first posts a visitor sees. |
| `tg-bot` | Design bot help and Mini Apps honestly: welcome flows, menus, moderation assists and the human who owns every automated action. |
| `tg-safety` | Protect the channel, group and members: scams, impersonation, account security, phone-number privacy and incident response. |
| `tg-audit` | Audit the whole presence from your own numbers and eyes: rhythm, pin, topics, moderation load and dead weight. |
| `tg-analytics` | Read channel statistics and your own counts back as decisions: views, forwards, reactions, comments, joins and leaves per post type. |
| `tg-experiment` | Design one-variable experiments judged on your own baseline: posting time, first-line style, poll placement, silent versus sound. |
| `tg-offer` | Plan paid channels, member offers and sponsored posts honestly: what members get, what stays free, and disclosure that travels with the forward. |

If a request spans skills, sequence them: research before
structure, pin before growth, audit before plan. Name the
sequence and run it in order.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation
can fail a draft.

1. **Input and Context.** Brand memory read, job named (inform,
   teach, gather, decide, sell), room named (channel, group,
   topic, discussion), notification policy stated.
2. **Research.** Repeated questions, poll results and numbers
   from material the team collected. No scraping, no invented
   subscriber counts.
3. **Generation.** The specialist drafts: post, pin, poll,
   topic map, moderation ladder, or offer.
4. **Scoring.** `tools/content_scorer.py` for the seven
   dimensions, `tools/hookscore.py` for first lines,
   `tools/caption_linter.py` for length, bait and disclosure.
   Components judged by reading are marked REVIEWED.
5. **Optimization.** Fix the weakest component concretely: the
   rewritten first line, not advice about the first line. Re-score.
6. **Validation.** FAIL overrides stop the draft: unfilled
   placeholder, prohibited claim, scam pattern, undisclosed
   sponsored or affiliate content, message over the length limit,
   forward bait.
7. **Final Output.** The receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component named and fixed, NEXT with one action.

## The seven dimensions

Broadcast, Structure, Participation, Safety, Trust, Brand,
Conversion. Weights and components live in
`intelligence/scoring/dimensions.json` and are editable. Scores
estimate quality against written criteria. They do not predict
views, growth or revenue, and no skill may present them as if
they do.

## Standing rules

- Numbers are the team's own or flagged `{{your number}}`.
- The first line carries the promise; it is read in the
  notification preview before anywhere else.
- Sponsored and affiliate content carries the disclosure line
  inside the post, where a forward cannot strip it.
- Forwards keep their attribution; member work moves only with
  permission.
- Nothing is posted, forwarded, pinned or automated by these
  skills. Drafts and scores only; the team acts.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/guidelines/platform-facts.md      channels, groups, bots, safety
shared/guidelines/writing-rules.md       posts, pins and rules
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
```
