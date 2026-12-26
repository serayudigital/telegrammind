---
name: tg-poll
description: Write polls and quizzes that teach you something: one clear question, options members can actually choose between, and a follow-up that closes the loop. Use before decisions members will feel.
---

# tg-poll

A poll is a question with a receipt. Members vote in two seconds and
judge you by what happens next: a poll whose result is never mentioned
teaches people to stop voting. This skill writes the question, the
options and the follow-up together, because the follow-up is where the
trust is.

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

- The decision the poll informs, stated honestly, including if it is
only curiosity
- Who should vote: everyone, or a named subset who live with the result
- The options you can genuinely act on, plus an escape option when
reality needs one
- When and where you will report the result and what changed

If a required input is missing, ask for it in one batched question.
Do not invent a number, a subscriber count, a result or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write one question that can be answered from experience, not
identity. 'Which topic should Friday cover?' beats 'Are you a serious
learner?'
2. Make options mutually exclusive, similar in length, and honest:
include 'none of these' or 'show me the results' when forcing a choice
would fake the data.
3. For a quiz, one correct answer with an explanation that teaches; the
explanation is the content, the vote is the hook.
4. Promise the follow-up in the poll post itself: when results land and
what they will change. Then keep the promise in the same channel.
5. Score with tools/content_scorer.py --type poll. Treat small vote
counts as small; report them as direction, never as mandate.

## Output

Return the TelegramMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Poll or quiz text with options ready to create
- Follow-up post drafted at the same time, with its date
- How the result will be read, including the small-sample caveat

## Example

'Which should the next live session cover?' with three topics members
asked for and a 'something else, in the comments' option. The follow-up
names the winner, the date, and what the runners-up get instead.

The example shows shape, not numbers to copy. Any figure in a real
draft is the team's own or it is flagged.

## Traps

- Polling a decision already made, then performing surprise at the
result
- Options that overlap, so the winner means nothing
- A quiz with a trick answer and no explanation
- Never reporting results, twice in a row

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
intelligence/trends/trend-signals.json
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      channels, groups, bots, safety
```
