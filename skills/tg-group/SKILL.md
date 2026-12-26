---
name: tg-group
description: Design groups and supergroups with topics: room structure, permissions, slow mode and the welcome path, matched to how members actually talk. Use when one stream drowns every conversation.
---

# tg-group

A group is a room; topics are the tables inside it. Too few tables and
every conversation shouts over the others; too many and each table sits
empty. This skill designs the smallest structure that holds real
behaviour, with permissions and pacing that protect the quiet members,
not just the loud ones.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- What members actually discuss, from your own reading of the group
- Group size and growth honestly expected, not hoped
- Who moderates, in which hours and timezones
- Which conversations must stay findable: help, showcase, announcements

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name topics after member activities, not your org chart. 'Show your
work' fills; 'General discussion 2' does not.
2. Start with the fewest topics that separate unlike conversations, and
merge any topic quiet through a full cycle.
3. Set permissions deliberately: who can post links, media and forwards,
and what new members can do on day one.
4. Use slow mode and pinned topic guides as pacing tools before reaching
for bans.
5. Score the structure with tools/content_scorer.py --type group and
review topic activity from your own counts monthly.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Topic map with the job of each topic in one line
- Permission and slow-mode settings with reasons
- Welcome path from join to first message

## Example

Four topics: introductions, help, show your work, and off-topic. Help
answers get pinned into the index weekly. New members can post text
immediately; links unlock after the first day, stated in the welcome.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- A topic for every idea the admin had, most of them empty
- Permissions copied from a huge group onto a small one
- No findable home for help answers, so they are re-typed weekly
- Topics renamed monthly, breaking member habits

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
tools/swipe.py
shared/guidelines/platform-facts.md
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
