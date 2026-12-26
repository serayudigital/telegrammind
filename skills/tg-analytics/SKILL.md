---
name: tg-analytics
description: Read channel statistics and your own counts back as decisions: views, forwards, reactions, comments, joins and leaves per post type. Use monthly or after a campaign.
---

# tg-analytics

Numbers are useful when they change a decision and dangerous when they
decorate one. This skill reads your own history - post type, views,
forwards, comments, joins - compares you to yourself, and says plainly
when the sample is too small to conclude anything. There is no benchmark
for your channel in your niche.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- Your history table: date, type, subscribers, views, forwards,
reactions, comments, joins, leaves
- Scores where drafts were scored, to test whether scoring helped you
- The decision this reading must inform
- Known context: holidays, incidents, partner posts that skew a week

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py on the history and read per-type rates per
1,000 subscribers, not raw totals.
2. Separate health from vanity: comments and forwards from distinct
members over subscriber count alone.
3. Check score-versus-outcome where scores exist; if higher scores did
not help, say so and adjust criteria.
4. Name small samples as small and refuse to rank them as winners.
5. End with one decision and the number you will watch next month to
judge it.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Reading of your history by post type, own baseline only
- Small-sample and context caveats stated
- One decision with its watch number

## Example

Digests earn fewer views but more forwards per 1,000 subscribers than
lessons, while lessons earn the comments. Decision: keep both, judge
digests on forwards and lessons on comments, revisit next month.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Comparing your views to a channel ten times your size
- Ranking post types on three posts each
- Reporting subscriber growth while leaves quietly match joins
- Inventing a benchmark to make a number sound good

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
