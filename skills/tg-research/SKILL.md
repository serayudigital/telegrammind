---
name: tg-research
description: Learn what subscribers and members need from material you collect yourself: repeated questions, poll results, discussion threads and exit reasons. Use before building topics, bots or offers.
---

# tg-research

Research here is listening with a notebook. The material already exists
in your discussion group, your polls and your support messages; this
skill turns it into decisions without scraping anyone or inventing
demand. Distinct members asking beats one loud member asking five times.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- The decision the research must inform, named before collecting
- Material you already hold: questions, polls, threads, support notes
- How member words will be quoted: consent, anonymised, or not at all
- The date by which you will decide, so research does not drift

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Collect repeated questions and group them by the job behind them,
counting distinct members per group.
2. Read poll results with their vote counts attached; small samples are
direction, not mandate.
3. Separate what members ask for from what they use: requested features
versus topics they actually post in.
4. Write the finding as a decision with its evidence and its weakest
point named.
5. Score the research summary with tools/content_scorer.py --type
generic before acting on it.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Findings grouped by job, with distinct-member counts
- Decision recommended, with evidence and caveat
- Quotes handled under the consent rule you stated

## Example

Help questions cluster on pricing, asked by many distinct members, while
the requested 'resources topic' sits empty. The decision: a pinned
pricing guide and a monthly pricing discussion, not a new topic.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Scraping other channels or groups for 'insights'
- Treating one vocal member as the membership
- Quoting private messages publicly without consent
- Research with no decision date, collecting forever

## What this skill does not do

- It does not post, forward, pin or moderate anything. It produces
  drafts, plans and scores; the team acts under its own accounts.
- It does not scrape Telegram or read private chats. Research works
  from what the team collects by hand, with member consent where needed.
- It does not predict views, growth or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/trend_analyzer.py
tools/analytics.py
intelligence/trends/trend-signals.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
