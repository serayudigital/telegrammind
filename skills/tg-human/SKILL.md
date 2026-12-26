---
name: tg-human
description: The AI-fingerprint pass for Telegram text: channel posts, pins and rules written like a person subscribers recognise. Use on any draft that sounds like a press release in a chat app.
---

# tg-human

Subscribers can smell generated text, and on Telegram it reads as a
stranger wearing the channel's name. This skill strips the fingerprints
- stock phrases, hollow enthusiasm, symmetrical lists - and puts back
the specific detail only this channel would include. It edits voice; it
does not invent facts to sound human.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `tg-core` instead of writing around the gap.

## Inputs

- The draft and where it will appear: post, pin, rules, welcome
- Voice examples from brand memory, including anti-examples
- Words the channel never says, from voice.md
- Facts in the draft that must survive editing unchanged

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py to find stock phrases and structural tells,
then read the draft aloud in your head.
2. Replace abstractions with the concrete: the date, the topic name, the
member example you have permission to use.
3. Vary sentence length the way the channel actually writes; break lists
that exist only for symmetry.
4. Apply tools/humanizer.py suggestions selectively, rejecting any that
change meaning or invent detail.
5. Re-score with tools/content_scorer.py so the human pass does not
quietly break the first line.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Edited draft with changes visible on request
- Stock phrases removed, listed
- Facts confirmed unchanged

## Example

'We are thrilled to announce an exciting update to our community
guidelines' becomes 'Two rule changes from Monday: links need context,
and price posts move to the offers topic. Here is why.' Same facts, a
person speaking.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Adding fake typos or slang to sound human
- Inventing a personal anecdote the operator never lived
- Smoothing away the channel's actual quirks
- Humanising a scam or spam draft instead of refusing it

## What this skill does not do

- It does not post, forward, pin or moderate anything. It produces
  drafts, plans and scores; the team acts under its own accounts.
- It does not scrape Telegram or read private chats. Research works
  from what the team collects by hand, with member consent where needed.
- It does not predict views, growth or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/humanizer.py
tools/detector.py
shared/knowledge/slop.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
