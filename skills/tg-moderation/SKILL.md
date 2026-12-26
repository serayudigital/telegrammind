---
name: tg-moderation
description: Moderate groups like a host: rules that are enforced, anti-spam settings, warnings, appeals and moderator wellbeing. Use to set policy before the first incident, not during it.
---

# tg-moderation

Moderation is hospitality with boundaries. Members accept firm rules
they can predict; they leave over arbitrary ones. This skill writes the
ladder before it is needed - warn, restrict, remove - tunes anti-spam
tools to catch bots without eating regulars, and protects the moderators
as carefully as the members.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- Rules you will actually enforce, in plain words
- Moderators, their hours, timezones and authority limits
- Spam and scam patterns already seen in your niche
- Appeal path: who reviews, how fast, and what can be reversed

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write rules as behaviours with consequences, posted in the pin and
the welcome, not buried in a document.
2. Set the ladder: private warning, temporary restriction, removal, ban,
with who may apply each step.
3. Tune anti-spam and permission settings against real incidents; review
what filters catch, because blind filters eat newcomers.
4. Script the hard messages in advance: warning, removal notice, appeal
reply, in the house voice.
5. Rotate duty and cap hours. A burned-out moderator becomes the
incident.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rule set with consequence ladder ready to pin
- Anti-spam and permission settings with reasons
- Message scripts for warning, removal and appeal

## Example

A first link-spam offence gets a private warning naming the rule; the
second gets a week of restricted posting; the third is removal with an
appeal path. The ladder is in the pin, so nobody meets it as a surprise.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Rules copied from a bigger group that nobody enforces
- Banning first and explaining never
- Filters tuned once and never reviewed
- One moderator on duty around the clock until they quit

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
shared/guidelines/platform-facts.md
intelligence/scoring/dimensions.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
