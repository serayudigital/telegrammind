---
name: tg-pinned
description: Design the pinned message as the front door: what this channel or group is, who it serves, where to start, and the rules that are actually enforced. Use when newcomers land and leave, or when the pin still describes last year.
---

# tg-pinned

The pinned message is the only post a newcomer is guaranteed to find. It
is a front door, not a trophy shelf: one screen that says what happens
here, who it is for, the first thing to do, and the house rules with
their consequences. A pin that needs scrolling to understand has already
failed the person it exists for.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- What happens here weekly, in one sentence a member would repeat
- The first action for a newcomer: read, reply, vote, or join the
discussion group
- The rules you actually enforce, and the consequence ladder
- The three links that matter most: start here, discussion, support or
archive

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Lead with the promise and the boundary: who this is for and who
should skip it, in the first two lines.
2. Give one first action with a copyable shape, such as the introduction
format or the poll to answer. One action, not a menu.
3. List only enforced rules, in plain words, with consequences nearby. A
rule nobody enforces teaches newcomers that all rules are decoration.
4. Close with the map: discussion group, archive or index, support path,
and when the next regular post lands.
5. Score with tools/content_scorer.py --type pinned. Check the pin again
whenever the rhythm, rules or links change, and date the revision.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Pinned message text ready to paste, readable in one screen
- First action and link map listed separately for review
- Review date and the trigger that should force the next revision

## Example

First lines: 'Weekly notes on running a small studio. New here? Read the
index below, then say hello in the discussion group with what you are
building.' Rules follow in four lines, each with its consequence.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Pinning an announcement from months ago and calling it onboarding
- Ten links with no order, so the newcomer clicks none
- Rules copied from another group that nobody here enforces
- No date on the pin, so nobody knows if it is still true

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
tools/beats.py
shared/guidelines/platform-facts.md
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
