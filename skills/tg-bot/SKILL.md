---
name: tg-bot
description: Design bot help and Mini Apps honestly: welcome flows, menus, moderation assists and the human who owns every automated action. Use before adding another bot.
---

# tg-bot

Bots are staff who never sleep and never explain themselves. A good bot
does mechanical work - welcomes, menus, reminders, spam catching - under
a named human owner, with permissions no wider than its job. This skill
designs the help before the tool, and refuses automation that
impersonates a person or harvests members.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- The mechanical job the bot will do, in one sentence
- Who owns it: who reviews its actions and answers for mistakes
- Permissions it truly needs, and those it must never hold
- What members are told about data the bot collects, if any

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the job and the failure mode first: what happens when the bot
is wrong, and how a member reaches a human.
2. Grant least privilege. A welcome bot does not need ban rights; a
moderation assist does not need to post as the channel.
3. Draft every bot message in the house voice, labelled as automated
where a member might mistake it for a person.
4. For Mini Apps, state what opens, what data it touches and what works
without it; no dark patterns at the door.
5. Test with a fresh account as a newcomer would meet it, then score the
message set with tools/content_scorer.py --type bot.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Bot job, owner and permission list with reasons
- Message set drafted in house voice, automation labelled
- Failure and human-escalation path named

## Example

A welcome bot sends the pin link and the introduction format, nothing
more. It cannot ban, cannot DM members unsolicited, and its messages end
with the moderator handle for a human reply.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- A bot impersonating the admin in conversation
- Permissions granted 'just in case' and never reviewed
- Collecting member data with no stated purpose
- Automated DMs to new members pitching an offer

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
