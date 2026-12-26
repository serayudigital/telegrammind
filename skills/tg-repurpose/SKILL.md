---
name: tg-repurpose
description: Turn one strong piece into channel posts, a poll, a discussion prompt and a pinned index entry without repeating yourself. Use when good material dies after one post.
---

# tg-repurpose

Good material deserves more than one shape, and subscribers deserve not
to read the same post four times. Repurposing on Telegram means changing
the job each time: the post teaches, the poll asks, the discussion
argues, the pin remembers. This skill plans the set so each piece earns
its notification.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- The source piece and the one idea inside it worth repeating
- What subscribers already saw, so nothing repeats verbatim
- The shapes available: post, poll, quiz, story, discussion prompt, live
topic
- The week it will run in, against the existing rhythm

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Extract the single idea and the strongest example. Everything else is
supporting material, not separate posts.
2. Assign each shape a different job: teach, ask, argue, remind,
archive. Two shapes with the same job merge into one.
3. Space the set across the rhythm with original posts between, and link
each piece back to the index or pin.
4. Rewrite openings per shape. The poll question is not the post's first
line with a question mark.
5. Score each piece with tools/content_scorer.py --type post or poll,
and check the set reads as a week, not a rerun.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The set listed by shape, job and slot in the rhythm
- Each piece drafted or outlined with its own opening line
- Index or pin update that keeps the set findable

## Example

A long guide becomes: the post with the core method, a poll on where
members get stuck, a discussion prompt with two member examples, and an
index line in the pin. Four notifications, four different reasons to
tap.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Posting the same text to channel, group and story on one day
- Splitting one post into five thin ones to fill the week
- Repurposing material you do not have rights to reuse
- No index update, so the set vanishes into scroll history

## What this skill does not do

- It does not post, forward, pin or moderate anything. It produces
  drafts, plans and scores; the team acts under its own accounts.
- It does not scrape Telegram or read private chats. Research works
  from what the team collects by hand, with member consent where needed.
- It does not predict views, growth or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py
tools/beats.py
shared/templates/content-brief.md
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
