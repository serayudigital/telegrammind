---
name: tg-channel
description: Design a broadcast channel: promise, rhythm, silent-versus-sound policy and the discussion link, sized to the hours you actually have. Use when starting a channel or when posting has become erratic.
---

# tg-channel

A channel is a promise about rhythm. Subscribers forgive a quiet week
they were told about; they mute a channel that shouts three times after
a month of silence. This skill designs the promise first - what lands,
how often, with sound or silent - and sizes it to the operator's real
week, not their best week.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- The promise in one sentence: who subscribes and what they reliably get
- Hours per week honestly available, including the bad weeks
- Material sources: original, curated, member work, or a mix with ratios
- Whether discussion is wanted, and who moderates it

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the promise and the boundary. A channel for everyone has a
rhythm for no one.
2. Set the rhythm below your maximum: the slots you can fill on a tired
week, with one buffer post kept ready.
3. Write the notification policy: which posts carry sound, which are
silent, and the rare case that breaks the rule.
4. Decide the discussion shape now: linked group with comments, separate
group, or none, and who hosts it.
5. Score the plan with tools/content_scorer.py --type generic and
revisit after a month of your own numbers, not a benchmark.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Channel promise, rhythm and notification policy in one page
- Buffer and bad-week plan named
- Discussion decision with its moderator named

## Example

Two posts a week, Tuesday lesson and Friday digest, both silent; sound
reserved for schedule changes. One buffer digest always ready.
Discussion linked, hosted by the same person who writes the posts.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Promising daily posts on a two-hour week
- Sound notifications on every post until subscribers mute everything
- A linked discussion group nobody reads
- Copying another channel's rhythm without its team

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
tools/analytics.py
intelligence/retention/retention-patterns.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
