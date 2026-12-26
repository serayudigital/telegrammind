---
name: tg-safety
description: Protect the channel, group and members: scams, impersonation, account security, phone-number privacy and incident response. Use before a growth push and after any incident.
---

# tg-safety

Telegram scams wear familiar faces: the fake admin, the cloned channel,
the 'support' account asking for a login code. This skill names the
patterns before members meet them, hardens the accounts that hold the
keys, and writes the incident script while everyone is calm.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- Admin accounts and who holds which permissions
- Scam patterns already seen in your niche, by name
- Where members report problems and who responds
- Phone-number and username privacy choices for admins and members

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the scams in the pin: nobody from this team asks for login
codes, passwords or payment by DM. Ever.
2. Harden admin accounts: two-step verification, active sessions
reviewed, recovery options current, least-privilege roles.
3. Teach privacy settings: who can see phone numbers, who can add
members to groups, how to spot a cloned channel by username.
4. Write the incident script: freeze posting, warn members in channel
and group, report, restore, and say what happened afterwards.
5. Score the safety surface with tools/content_scorer.py --type generic
and rehearse the script once before it is needed.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Scam warning text ready for the pin, patterns named
- Admin hardening checklist with owners
- Incident script with roles and order of actions

## Example

The pin carries: 'Admins never DM you first about money or codes. Our
only username is spelled in this pin; anything else is a clone.' When a
clone appears, the warning post goes out within the hour, from the real
channel.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Warning members vaguely to 'stay safe' with no patterns named
- One admin account with no two-step verification holding everything
- Phone numbers visible to every group member by default
- No incident script, so the first scam is handled by improvisation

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
