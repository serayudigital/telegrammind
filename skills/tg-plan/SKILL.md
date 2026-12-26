---
name: tg-plan
description: Build a channel and group plan sized to real operator hours: rhythm, rituals, growth and offers in the right order. Use quarterly or when activity feels busy but hollow.
---

# tg-plan

Plans fail on arithmetic, not ambition. This skill counts the hours
first - writing, moderating, hosting, answering - then sequences the
work so trust is built before growth is chased and growth before
anything is sold. A smaller plan kept for a quarter beats a grand plan
abandoned in week three.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- Operator and moderator hours per week, honestly, per person
- Current rhythm and where it already slips
- The one outcome this quarter: steadier rhythm, livelier discussion, or
first offer
- What will stop or pause to make room

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit the current week before planning the next: posts shipped,
discussions hosted, questions answered, hours spent.
2. Sequence in order: rhythm reliability, then participation rituals,
then growth, then offers. Skipping ahead spends trust you have not
built.
3. Give every recurring item an owner and a bad-week version. Unowned
rituals die quietly.
4. Set the review date and the numbers you will read: your own views,
forwards, comments and joins, compared to your last quarter.
5. Score the plan with tools/content_scorer.py --type generic; cut until
the hours fit with room to spare.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Quarter plan with owners, rhythm and bad-week versions
- Stop list naming what pauses to fund the plan
- Review date and the own-baseline numbers to read

## Example

Quarter one: hold two posts a week, host one discussion prompt, no
growth push. Quarter two adds a monthly live session only if the rhythm
held. The offer waits until members ask for it twice.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Planning growth before the rhythm is reliable
- Rituals with no owner and no bad-week version
- Counting moderator hours you wish you had
- No stop list, so the plan is pure addition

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
intelligence/performance/performance-model.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
