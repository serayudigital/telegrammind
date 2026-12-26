---
name: tg-forward
description: Curate and forward with attribution: what to pass on, how to credit the source, and the sentence that says why it belongs in your channel. Use for digests, reposts and community spotlights.
---

# tg-forward

Forwarding is editing. Every forward tells subscribers 'this is worth
your attention and I stand behind sending it', whether you wrote it or
not. This skill protects the two things forwards spend: the original
author's credit and your subscribers' trust that you actually read what
you pass on.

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

- The original post and its author or channel, named exactly
- Why it belongs here, in one sentence your subscribers would accept
- What you add: context, disagreement, a question, or an honest nothing
- Permission or licence where the material needs it, especially member
work

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the whole thing first. Forwarding unread material is how a
channel becomes a rumour pipe.
2. Keep the original attribution intact. If you quote instead of
forward, name the source and link the original post.
3. Add your sentence: why this, why now, what to notice. A bare forward
asks subscribers to guess why you sent it.
4. Check the claim before amplifying it. Your channel's name travels
with the forward; a correction later reaches fewer people.
5. Space forwards inside your own rhythm. A channel that mostly forwards
is a mirror, and subscribers eventually follow the original.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Forward with your framing sentence ready to post
- Source credit line exactly as it will appear
- Note on what was verified and what is opinion

## Example

A member's teardown forwarded with: 'Shared with permission. The pricing
table in the middle is the part worth your ten minutes; we disagree with
the last step and say why in the discussion.' Credit intact, value
located, disagreement owned.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Stripping the source and reposting as your own find
- Forwarding a claim you have not checked because it fits the niche
- Member work shared without asking, however proud you are of them
- Three forwards in a row with no original post between them

## What this skill does not do

- It does not post, forward, pin or moderate anything. It produces
  drafts, plans and scores; the team acts under its own accounts.
- It does not scrape Telegram or read private chats. Research works
  from what the team collects by hand, with member consent where needed.
- It does not predict views, growth or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/caption_linter.py
shared/guidelines/writing-rules.md
intelligence/scoring/dimensions.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
