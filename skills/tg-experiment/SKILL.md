---
name: tg-experiment
description: Design one-variable experiments judged on your own baseline: posting time, first-line style, poll placement, silent versus sound. Use when the team argues from taste.
---

# tg-experiment

An experiment is an argument settled in advance. This skill changes one
variable, states the number that will judge it before running, and
protects subscribers from being treated as lab material: no deceptive
posts, no fake scarcity, no withholding the good stuff to manufacture a
result.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/voice.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- The argument to settle, as a testable question
- Your baseline for the judging number, from your own history
- The one variable that changes and everything held constant
- How many posts or weeks before you will read the result

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the hypothesis and the judging number before the first test
post. Changing the metric afterwards is storytelling.
2. Change one variable: first-line style, slot, format or notification
policy. Two changes teach nothing.
3. Run long enough to escape one loud week; state the minimum sample in
the plan.
4. Read with tools/analytics.py against baseline, caveats attached, and
decide: adopt, drop, or run longer.
5. Tell subscribers what changed when it affects them; experiments on
rhythm are announced, not smuggled.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Experiment plan with hypothesis, variable and judging number
- Minimum sample and reading date stated
- Decision rule written before results exist

## Example

Four Friday digests alternate change-first and question-first openings,
judged on forwards per 1,000 subscribers against the previous month. The
winner becomes house style; the result is shared in the discussion group
either way.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Changing time, format and topic at once, then crediting one
- Reading results after a single post
- Deceptive subject lines as a 'test'
- Moving the judging number to whichever moved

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
tools/hookscore.py
intelligence/performance/performance-model.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
