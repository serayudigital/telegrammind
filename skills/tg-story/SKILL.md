---
name: tg-story
description: Plan Telegram Stories with a job: behind the scenes, reminders and faces, without turning the channel into a second feed. Use when Stories exist but say nothing the posts do not.
---

# tg-story

Stories are the hallway, not the hall. They carry faces, process and
reminders for people who already care; they do not carry announcements
that must be found later. This skill gives each story one job and a
reason to exist beside the channel rhythm, instead of duplicating posts
in a taller format.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- The job: remind, show process, introduce a person, or point to a post
- The one frame or sequence that carries it, and what the viewer should
do
- How it connects to the channel or group without repeating them
- Who appears, and their consent to appear

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the job in one word before filming anything. A story without a
job becomes filler subscribers learn to skip.
2. Open on the human or the object, not a logo. The first frame decides
whether the sequence is watched.
3. One idea per sequence, text readable at arm's length, the action
(reply, vote, open the post) stated once.
4. Keep essential information in posts and pins. Anything a newcomer
must find next week does not live only in a story.
5. Review against the rhythm: stories support the week's posts, they do
not compete with them for the same announcement.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Story sequence outline with the job of each frame
- The post or pin it points to, named
- Consent and credit notes for anyone who appears

## Example

A three-frame sequence before a live session: the host's desk, the one
question the session answers, and the time with a reply prompt for
questions. The details live in the pinned post; the story only gathers
people.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Reposting the channel announcement as a story, word for word
- Putting the only copy of a schedule change in an expiring format
- Faces of members or clients without asking first
- Daily stories with no job, training subscribers to ignore the ring

## What this skill does not do

- It does not post, forward, pin or moderate anything. It produces
  drafts, plans and scores; the team acts under its own accounts.
- It does not scrape Telegram or read private chats. Research works
  from what the team collects by hand, with member consent where needed.
- It does not predict views, growth or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/hookscore.py
shared/guidelines/writing-rules.md
intelligence/hooks/hook-patterns.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
