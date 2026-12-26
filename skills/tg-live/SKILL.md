---
name: tg-live
description: Plan voice chats and live sessions people show up to: topic promise, run-of-show, questions and the recap post. Use before announcing a live session.
---

# tg-live

Live sessions fail on vagueness, not production value. Members show up
for a named question answered by a named person at a stated time, and
they return when the recap respects those who could not attend. This
skill plans the promise, the running order and the recap as one piece of
work.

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

- The one question or outcome the session promises
- Host, guests and their consent to be recorded or quoted
- Time with timezone, duration and capacity honestly stated
- How questions are collected before and during

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Announce with the outcome first: what attendees will be able to do or
decide afterwards, then time and place.
2. Write a run-of-show with segments and timings, including where
questions enter and how the session ends on time.
3. Collect questions in advance in the discussion group so quiet members
are heard and the host can prepare.
4. Moderate the room: speaking order, mute discipline, and the rule for
self-promotion, stated at the start.
5. Post the recap within a day: decisions, best questions credited by
name, and the recording or notes link if consented.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Announcement post with outcome, time and timezone
- Run-of-show with segments, timings and question points
- Recap outline drafted before the session runs

## Example

'Pricing clinic: bring one offer, leave with a price you can defend.'
Thursday 19:00 WIB, one hour, questions collected in the discussion
topic. Recap posts Friday with three worked examples, credited with
permission.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Announcing 'live session soon' with no outcome or time
- No question collection, so the loudest voice sets the agenda
- Running long every time until members stop planning around it
- No recap, punishing everyone in another timezone

## What this skill does not do

- It does not post, forward, pin or moderate anything. It produces
  drafts, plans and scores; the team acts under its own accounts.
- It does not scrape Telegram or read private chats. Research works
  from what the team collects by hand, with member consent where needed.
- It does not predict views, growth or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/beats.py
tools/content_scorer.py
intelligence/hooks/hook-patterns.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
