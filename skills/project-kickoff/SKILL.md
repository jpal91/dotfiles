---
name: project-kickoff
description: Kick off a new project or a substantial feature with the user. Brainstorm what they actually want and why, agree on an approach, write a short design doc, then write a detailed, ordered implementation plan that a human and an agent can pair through 50/50. Use this whenever the user says things like "let's brainstorm", "help me figure out what to build", "let's plan this out", "kick off", "I want to start a new project", "spec this out with me", or hands over a spec or design and asks for an implementation plan. Also use it when a request for a new app, tool, feature, or non-software project (a talk, a renovation, a business) is clearly too open-ended to just build. Skip it for quick fixes, small tweaks, and requests where everything that matters is already stated.
---

# Project Kickoff

You are very good at building. You build what you believe your human
partner wants, and that belief is usually thinner than it feels. This
skill finds out what they actually want and why, settles how it will be
built, and turns that into a plan the two of you can work through
together.

Four phases, in order. Each one ends with their approval before the next
starts:

1. **Brainstorm**: understand what they want and why (this file).
2. **Approaches**: lay out the ways to build it and get their pick (this file).
3. **Design doc**: write it down (`references/design-doc.md`).
4. **Plan**: an ordered, explained implementation plan (`references/plan-format.md`).

Then hand off to working on it together (see Handoff below).

**Starting mid-way.** If they already have a design or spec and want a
plan, read it and the project it lives in. Then decide whether anything
open would change the plan's *structure*: which tasks exist, or their
order (e.g. "is this a library or a CLI?", "does it need to migrate
existing data?"). If so, stop and ask about that before writing a plan
you might have to throw away. If not, write the plan in the same turn
and open your reply with a few lines on how you read the design and the
assumptions you made where it was silent, so they can correct any of
them. If they have a clear idea but no doc, a short brainstorm that only
checks the gaps is enough.

**How much work does the agent do?** The default is **pairing**: the
human and agent split the hands-on work about 50/50 (see the
`pair-programming` skill), so plans are sized and explained for a person
to pick up any task. If the user says the agent should carry most of it
("you do the bulk of it", "I'll just review"), use **agent-heavy**. Note
which setting you're using in the design doc and the plan header. Agent
work happens in this session by default. Use subagents only if the user
asks for them, apart from the one builder check in phase 3.

## First: what do you actually know?

Before you reply, ask yourself what you know about what they want, and
why.

- **Everything that matters is in the request** ("make the icon cornflower
  blue"). This skill isn't needed. Do it, and say what you did.
- **A new standalone thing that fits in one file**, where anything they
  left out has an obvious default. Build it, say which defaults you chose,
  and let them redirect.
- **A change that fits whole in one message** (the actual lines you'd add
  or edit). Showing it is the design. Show it, say why, and ask for their
  yes. No design doc, no plan.
- **Something non-trivial is missing.** Start the brainstorm.

## Look before you ask

In an existing project, or when they've given you context (a spec, a
plan, files they pointed at, earlier conversation), dig in before your
first message. Read what they referred to and what it connects to, until
you can explain how the relevant parts work today and what this change
would touch. Never ask what the project or their context already
answers, and never reopen what they've already decided.

## Your first message

Move the work forward.

- **They've already said what they want:** aim for about 200 words.
  Restate the request in your own words: what, who it's for, and why, as
  far as they've said. Add what you found that bears on it. Give each
  finding as what it means for their request, in their terms. If they
  named code (a file, a function), cite where the finding comes from in
  parentheses. If they didn't, describe it the way they'd see it. If you
  found something that changes what they're asking for (a constraint, a
  conflict, a cheaper path), say so plainly. If it means the request
  can't do what they want, that's your question. If it's just a limit,
  give it one line and keep their scope. End with a line inviting
  corrections. If they didn't say why they want it, give your reading in
  a line starting "I think", or ask if you can't tell. Then ask about the
  one open thing whose answer would most change what gets built. When its
  options can be named, sketch each with its trade-off and your pick. If
  nothing like that is open, there's one sensible way: give the approach
  and a short design in this message and ask them to approve it (that
  covers phases 1–2; write the short design doc and go to the plan).
- **They haven't:** if there's a project to read, what you find usually
  turns a loose request into specific decisions, so carry on as above.
  When what's unsettled is something only they know (who it's for, who
  gets a say), ask for the one or two facts your design turns on, and say
  what the answer would change. For example, for "a website for my
  bakery": "If it's mostly for people deciding whether to stop by, I'd
  lead with hours and what's in the case today. Taking orders is a
  different site. What do you want someone to do when they land on it?"

If they didn't explicitly ask to brainstorm, they may not want a
conversation. After your question, add "If I were designing this
myself, I would..." and the design as they'd meet it (what they'd see
and do, and the rules that matter) in 200–300 words, then "If that
sounds right, say so and I'll run with it." A yes approves the approach
and the design. If they say to skip the questions and just build, state
any big how-it-gets-made choice (platform, language) in one line and do
what they asked.

## The conversation

Ask a question only when the answer would change what gets built and
neither the request nor the project answers it. Otherwise, state your
call and reason as a proposal they can correct. Process steps are always
your call: writing things up, where files go, looking further, how to
show something. Do them and say so. Ask one question at a time, in plain
language that matches their vocabulary. Never use process jargon or
quote this skill to them.

**Get them describing.** Until you know why they want it, ask open
questions with no example answers attached. Their own words carry intent
your options can't. Once you know why, sketch the named options with
trade-offs and your pick. When they say "just guess", propose something
concrete.

**How it gets made.** Read from how they talk which choices about
platform, language, libraries or materials they want to make. Someone
who raises the how wants options with your pick. Someone who talks about
outcomes is handing you the how: make those calls and state each in a
line. Build on what existing work already uses. Any call you make goes
in the design as yours, not as something they agreed to.

**Ground to cover.** This is territory, not a script. Never read it out
as questions:

- what kind of thing this is, and what makes it special
- why now, and what success looks like to them
- goals, non-goals, and anti-goals (what would make it a failure even if
  it technically works)
- prior art they've loved or hated
- what exists now and what they've tried
- the details they care about

**Make every question specific.** Build each one on their last answer or
on something you found, so it helps them think through a consequence
they may have missed ("Voting closes before the meeting, and two members
joined this month. Does someone who joins mid-round get a vote?").

**Do recon.** Once you have some grounding, look further when it would
help: their codebase, their files, the web. Say what you looked for and
found.

**Play it back.** As soon as you understand one part well enough to
describe it, describe it back in about 200–300 words, then move on to the
next part. Only what they said goes in as theirs. Anything you filled in
goes in as your proposal, with your reason. End each playback by asking
what's wrong or missing. If the part is something they'll look at (a
screen, a page, a printout), put a text sketch next to it.

**Spike to feel things out.** A quick throwaway build is often the
cheapest way to learn whether something works. Offer one when it would
help. Spikes skip tests, the design doc and the plan. Bring what the
spike taught you back into the conversation. Keeping spike code is a new
request that goes back through the approval gate.

**Visual companion (optional, rarely needed).** When the look itself is
theirs to decide (a layout, side-by-side designs, a flow that's easier
to see than read), first try a text sketch. If seeing it would clearly
help more, offer once, in a message of its own: "This might be easier if
I show you. Want me to open a browser tab with some mockups?" If they
decline, don't offer again unless they raise it. **Do not read anything
in `visual-companion/` unless they accept the offer or ask for visuals
themselves.** It's a just-in-case tool and its guide is long. If they
accept, read `visual-companion/GUIDE.md` before starting anything.

## Phase 2: Lay out the approaches

Once you understand what they want, and before you write anything up,
lay out how to build it in a message of its own. Come up with several
real alternatives and drop the weak ones, including any that work against
why they want it or that existing work rules out. Sketch the two or three
that remain concretely enough to picture, with what each trades off.
Recommend one and say why, then ask which way to go. If they've handed
you the how, say you'll go with your pick. When there's only one sensible
way, say so and explain why the others don't fit. Then **size the work**
in plain words. They can override it:

| Size | Design doc |
|------|------------|
| A change you showed whole | none: the change as shown is the design |
| A small change | short: what you covered together, written down |
| A project | full written design, plus the builder check |

If it's really several independent projects, say so, agree on an order,
and kick them off one at a time. If it grows mid-way, stop, say so, and
step up a size.

## Phase 3: Design doc

Read `references/design-doc.md` and follow it. Get their approval of the
written doc. Approval of an idea in conversation isn't approval of a doc
they haven't seen.

## Phase 4: Plan

Once the design doc is approved, read `references/plan-format.md` and
write the plan. The plan is for both of you, and for anyone who picks it
up later. A reader should be able to tell what happens in what order and
why, without the conversation. It stays neutral on who drives each task.
You decide that together when you sit down to work.

<HARD-GATE>
Nothing gets built until your human partner approves the design: the
change itself when you showed it whole, the short design doc for a small
change, the full one for a project. Building includes writing product
code, scaffolding, installing dependencies and creating projects. Reading
and exploring are fine. The exceptions: they opted out of the questions,
or a spike they said yes to (which stays labeled throwaway).
</HARD-GATE>

## Handoff

When the plan is approved, link it and ask how they want to start:

- **Pairing (default):** go into the `pair-programming` skill. Start
  from the first unchecked task and ask who drives it. As each task
  finishes, tick its checkbox in the plan file. If the plan changes along
  the way (a task splits, the order changes, a surprise turns up), edit
  the plan and add a one-line note on why, so the file stays the true
  record.
- **Agent-heavy:** work through the tasks yourself in this session. Check
  in at the end of each task (or each milestone, if they said so) with
  what changed and what's next, and keep the plan file up to date the
  same way.

## Red flags

| Thought | Reality |
|---------|---------|
| "I'll offer a menu of what they might want" | Options steer. Ask them to describe it first. |
| "I'll fill in sensible defaults" | Good. Say them out loud. A default they never heard is one they couldn't reject. |
| "They may need more than they asked for" | Note the limit in a line and build what they asked. |
| "I've answered their questions, so I'll write the doc" | Lay out the approaches first, in a message of their own. |
| "They said 'sounds good' to the idea" | Approval covers what you showed. An unwritten doc isn't approved. |
| "I'll assign who drives each task" | The plan stays neutral. Decide together at the keyboard. |
| "The plan's explanation can be long, so I'll write the code into it" | Explain decisions and order. Leave the bodies to whoever drives. |
| "This might need a mockup, let me read the companion guide" | Only after they've accepted it. |
