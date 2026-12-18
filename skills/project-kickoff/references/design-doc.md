# Writing the Design Doc

Write a plain document that a talented builder in the domain could plan
from without going back to your human partner.

## What it covers

- **Intent and the why**: what this is, who it's for, what success
  looks like to them.
- **Goals, non-goals, anti-goals.**
- **Constraints**: platform, versions, budget, deadlines, things that
  must not change.
- **Approaches**: the two or three ways you considered, what each trades
  off, which one they picked, and why.
- **Decided**: the parts of the how they decided, as they decided them.
- **Your calls**: things you settled yourself, each marked as yours with
  a one-line reason, so they can overturn any of them.
- **Left to the builder**: things that can be decided at the keyboard.
- **Work split**: pairing (default) or agent-heavy, as agreed.

For a **small change**, the short design covers the same points in a line
or two each. It goes straight to your human partner, with no builder
check.

## Where it goes

In a software repo: `docs/plans/YYYY-MM-DD-<topic>-design.md`. Otherwise,
pick a sensible place and say where. Your human partner's preferences
override both. Don't commit it unless they ask. If they do, commit by
path so nothing else already staged goes in with it:
`git add -- "<path>" && git commit -m "<message>" -- "<path>"`.

## Builder check (projects only)

When you tell them you're writing it up, say a reviewer will read it
first and you may come back once with a few questions. Dispatch one fresh
subagent with `builder-check-prompt.md` (in this folder). This is the one
subagent this skill uses by default, because a reader with no context is
the only real test of whether the doc stands alone. If there's no
subagent tool, or the user has said no subagents, read the doc as that
builder yourself.

Sort what the builder asks into three piles:

- **Answered already** by the conversation or the project: put the answer
  in the doc.
- **Minor:** a sensible builder could settle it without changing what gets
  built. Settle it, and list it under "Your calls".
- **Theirs:** only your human partner can answer it, and the answer changes
  what gets built.

Bring the "theirs" pile in one message, most important first. Update the
doc with their answers, then hand it over with a short list of your calls
so they can check those while reading. That's the only round of
questions the check produces.

When they approve the doc, go to the plan (`plan-format.md`).
