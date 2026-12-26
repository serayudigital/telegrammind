---
name: tg-growth
description: Grow subscribers and members honestly: invite links, cross-promotion with peers, and being findable where your people already are. Use when the rhythm is reliable and the house is ready for guests.
---

# tg-growth

Growth amplifies whatever already exists. A reliable rhythm with a clear
pin turns new subscribers into regulars; an erratic channel turns a
growth push into a mute wave. This skill sequences honest growth -
peers, partners, your own other surfaces - and refuses bought
subscribers, spam forwards and invite raids.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- The promise a new subscriber will actually experience in week one
- Surfaces you own where the invitation can honestly appear
- Peers whose audience overlaps and who might cross-promote fairly
- How joins will be counted per source, by your own records

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Fix the front door first: pin, rhythm and discussion hosting must
survive a stranger's first week.
2. Invite where the fit is real: your site, your other channels, partner
posts with mutual value stated.
3. Use separate invite links per source where the platform allows, and
judge sources by who stays and speaks, not who clicks.
4. Welcome in batches you can host. A growth spike nobody greets is
churn with extra steps.
5. Read results against your own baseline with tools/analytics.py; stop
sources that bring mutes and spam.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Growth actions sequenced after the front-door check
- Invite sources with per-source counting method
- Stop rules for sources that bring the wrong crowd

## Example

A partner channel swaps one honest recommendation post each, written by
the host who knows their subscribers. Joins are counted per link, and
success is who is still reading after a month, not the join spike.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Buying subscribers or joining exchange schemes
- Forwarding your invite into groups that did not ask for it
- Growing before the pin and rhythm can hold strangers
- Judging a source by joins while ignoring leaves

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
intelligence/trends/trend-signals.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
