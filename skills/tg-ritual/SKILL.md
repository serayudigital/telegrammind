---
name: tg-ritual
description: Design recurring rituals members build habits around: weekly prompts, show-and-tell, digest days and live sessions on a promised cadence. Use when activity depends on the admin posting first.
---

# tg-ritual

Rituals are promises with a calendar. Members return for the thing that
happens every Friday without being chased, and they forgive a small
ritual kept over a grand one cancelled. This skill designs rituals sized
to the host's real week, with a bad-week version that keeps the promise
at lower effort.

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

- The cadence you can keep on a tired week, and who hosts
- What members do in the ritual: show, answer, build, review
- How contributions are recognised and archived
- The bad-week version that still counts as keeping the promise

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Pick one ritual and one slot. Two new rituals at once split the habit
you are trying to build.
2. Make participation easy to do badly: a copyable format, an example
from the host, permission to be brief.
3. Host visibly: open on time, reply to contributors by name, close with
a summary that credits people.
4. Archive the best into the pin or index so the ritual accumulates
value instead of scrolling away.
5. Judge by distinct participants over weeks from your own counts, not
by message volume in one loud session.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ritual design with slot, host and bad-week version
- Participation format members can copy
- Recognition and archiving habit named

## Example

Friday show-and-tell: one screenshot or paragraph, host posts first,
every contributor gets a named reply, the best three land in the digest.
Bad-week version: the prompt posts with last week's highlights and no
live hosting.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Launching three rituals in one week and keeping none
- A ritual only the admin participates in, performed at members
- Cancelling silently and hoping nobody notices
- No archive, so good work vanishes weekly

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
tools/analytics.py
intelligence/retention/retention-patterns.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
