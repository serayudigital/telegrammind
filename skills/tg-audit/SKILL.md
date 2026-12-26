---
name: tg-audit
description: Audit the whole presence from your own numbers and eyes: rhythm, pin, topics, moderation load and dead weight. Use quarterly or when growth stalls.
---

# tg-audit

An audit is a stranger's walk with the operator's numbers. This skill
checks the promise against the last month of reality: posts shipped
versus promised, topics alive versus listed, moderation load versus
moderators. It ends in a short fix list, not a report nobody acts on.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- Last month of posts, topics and rituals as they actually happened
- Your own counts: views, forwards, comments, joins, leaves
- Moderation incidents and hours, honestly recorded
- The promise and rhythm from brand memory

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Compare promised rhythm to shipped posts; name the gap without
excuses and resize the promise if needed.
2. Walk the front door as a stranger: description, pin, last ten posts,
discussion tone.
3. List dead weight: quiet topics, unused bots, stale pins, rituals
nobody attends. Merge, archive or remove.
4. Read numbers against your own baseline with tools/analytics.py; small
samples named as small.
5. End with three fixes maximum, ordered by member impact, each with an
owner and a date.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Audit findings against promise, rhythm and numbers
- Dead-weight list with merge or remove decisions
- Three fixes with owners and dates

## Example

The audit finds the Friday digest slipped three weeks in four, the
resources topic is empty, and comments cluster on lesson posts. Fixes:
digest moves to a buffer-backed slot, resources topic merges into the
pin index, lessons get the discussion prompt.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Auditing against another channel's numbers
- A twenty-item fix list that guarantees none happen
- Counting subscribers while ignoring mutes and leaves
- Keeping dead topics because deleting feels like failure

## What this skill does not do

- It does not post, forward, pin or moderate anything. It produces
  drafts, plans and scores; the team acts under its own accounts.
- It does not scrape Telegram or read private chats. Research works
  from what the team collects by hand, with member consent where needed.
- It does not predict views, growth or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py
tools/swipe.py
intelligence/performance/performance-model.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
