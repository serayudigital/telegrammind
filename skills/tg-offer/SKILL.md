---
name: tg-offer
description: Plan paid channels, member offers and sponsored posts honestly: what members get, what stays free, and disclosure that travels with the forward. Use before charging anyone or accepting a sponsor.
---

# tg-offer

Money changes the contract. Subscribers who trusted a free channel judge
a paid offer by what stays free, and a sponsored post by whether the
disclosure survives forwarding. This skill writes the offer, the free
line and the disclosure together, with prices from brand memory and
never from memory.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/products.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- What is offered, for whom, at what price from products.md
- What stays free forever, stated as a commitment
- Who should skip it, honestly
- Sponsor or affiliate relationship and the disclosure line

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the offer in one sentence with price and period; vague value at
a precise price reads as a trap.
2. Draw the free line before the paid list: the rhythm and discussion
members already have do not move behind a paywall.
3. Put disclosure in the post itself, early enough to survive a forward
preview, in the exact line from voice.md.
4. Name support and cancellation paths before launch, staffed by a
person members can reach.
5. Score with tools/content_scorer.py --type offer; undisclosed
sponsorship fails validation outright.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Offer post with price, free line and disclosure ready
- Who should skip it, stated in the draft
- Support and cancellation path named

## Example

A paid channel adds worked examples and a monthly clinic; the free
lesson and digest stay exactly as they are. The launch post says so in
the second line, with the price, the skip-this-if line and the
cancellation path.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Moving the existing free rhythm behind the paywall
- Disclosure buried after the link, lost on forward
- Prices stated from memory instead of products.md
- Scarcity countdowns that reset every week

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
tools/caption_linter.py
intelligence/scoring/dimensions.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
