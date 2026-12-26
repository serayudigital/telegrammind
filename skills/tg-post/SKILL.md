---
name: tg-post
description: Write channel posts that survive the notification preview: one idea, a first line that carries the news, and a rhythm subscribers can trust. Use for announcements, digests, lessons and updates in a broadcast channel.
---

# tg-post

A channel post is read twice: once as a notification preview on a lock
screen, once in the channel if the preview earned the tap. Most posts
fail at the first reading. This skill writes for the preview first and
the scroll second, because a subscriber who mutes the channel is gone in
every way that matters, however large the subscriber count looks.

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

- The one idea of the post, in a sentence a subscriber would repeat
- Who it is for, and who can skip it without missing anything
- The single action, link or reply you want, or an honest none
- Where it sits in the rhythm: regular slot, breaking update, or series
part

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the first line as the whole promise: the change, the finding or
the question, with the date when timing matters. Greetings and throat-
clearing come after, if at all.
2. Cut to one idea. A post with two ideas becomes two posts or a digest
with a contents line; subscribers forward single ideas, not bundles.
3. Structure for the scroll: short paragraphs, the link or button after
the value, media caption treated as its own post with the 1,024
character caption limit in mind.
4. Decide the notification honestly: silent post for routine rhythm,
sound only for time-sensitive news subscribers asked to be woken for.
State the choice in the draft notes.
5. Score with tools/content_scorer.py --type post and lint with
tools/caption_linter.py. Fix the weakest component, then re-run.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Post text ready to paste, first line carrying the promise
- Notification decision (silent or sound) with the reason, listed
separately
- Slot in the weekly rhythm and the series label if it has one

## Example

First line: 'The Friday digest moves to Thursday from this week.' Then
why, what stays the same, and where to reply. Posted silent, because the
change is days away and regulars will see it in rhythm.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Opening with a greeting and burying the news in paragraph three
- Posting three times in an hour after a silent week, training
subscribers to mute
- A link with no sentence saying what is behind it
- Editing a post silently after subscribers acted on the old version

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
intelligence/hooks/hook-patterns.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
