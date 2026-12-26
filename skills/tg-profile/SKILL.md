---
name: tg-profile
description: Audit the public face: channel and group name, photo, description, username and the first posts a visitor sees. Use before a growth push or partner cross-promotion.
---

# tg-profile

A visitor decides in one screen: name, photo, description, subscriber
count and the last few posts. This skill audits that screen as a
stranger reads it, checking that the promise, the rhythm and the front
door agree with each other before you invite anyone new to look.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- Current name, username, photo and description exactly as shown
- The promise and rhythm from brand memory to compare against
- Last ten posts as a visitor would scroll them
- Where visitors arrive from: search, forwards, partner links

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the description as a stranger: who is this for, what lands
weekly, who should skip it, in that order.
2. Check name and username are sayable, spellable and free of
impersonation risk; note lookalike handles to warn about.
3. Scroll the last ten posts for proof of life: rhythm kept, variety
present, no stale announcement on top.
4. Confirm the pin matches the description; a visitor who taps through
should meet the same promise twice.
5. Score with tools/content_scorer.py --type profile and fix the weakest
surface first.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Audit of name, photo, description, username and recent posts
- Rewritten description ready to paste
- Fix list ordered by visitor impact

## Example

Description rewritten from 'Official channel for updates and more' to
'Weekly pricing notes for small studios. Lesson Tuesday, digest Friday.
Discussion linked; offers topic for members.' A stranger now knows
whether to stay.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Description stuffed with keywords and no promise
- A username one letter from a bigger channel, inviting confusion
- Last post months old above a growth announcement
- Photo that is unreadable at avatar size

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
shared/knowledge/profile_rubric.json
intelligence/seo/seo-rules.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
