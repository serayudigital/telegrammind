---
name: tg-discussion
description: Host the discussion group linked to your channel: comment prompts, thread hygiene and closing loops so posts become conversations. Use when comments are silent or hostile.
---

# tg-discussion

Comments are where a broadcast becomes a community, and where it can
curdle. A linked discussion group needs hosting: prompts that invite
experience, threads that stay findable, and visible follow-through when
members contribute. Silence and hostility are both usually hosting
problems before they are member problems.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- Which posts get discussion prompts and which stay broadcast-only
- Who hosts, in which hours, and who covers absence
- House rules for comments and the consequence ladder
- How good comments get recognised: pinned, forwarded, thanked by name

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. End posts that want comments with one specific question members can
answer from experience, not a generic 'thoughts?'
2. Host the first hour: reply to early comments by name, ask the follow-
up, and model the tone you want repeated.
3. Keep threads findable: summarise long discussions, pin the summary,
and link it from the index.
4. Close loops in public: when a comment changes a decision or a post,
say so where the commenter can see it.
5. Score prompts with tools/content_scorer.py --type post and read
comment counts per post type from your own records.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Discussion prompts matched to post types
- Hosting rota and first-hour routine
- Loop-closing habit with examples drafted

## Example

A lesson post ends with: 'Where does this break in your setup? One
sentence is enough.' The host replies to the first comments, pins the
best workaround, and credits its author in Friday's digest.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Ending every post with 'comment below' and hosting none of them
- Letting the first hostile comment set the tone unanswered
- Deleting disagreement instead of moderating behaviour
- Good comments never recognised, so only complaints remain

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
tools/analytics.py
intelligence/retention/retention-patterns.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
