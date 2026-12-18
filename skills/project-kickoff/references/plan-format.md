# Writing the Plan

## Who it's for

The plan is a shared map for a human and an agent who will take turns
at the keyboard, and for anyone (person or fresh agent) who opens it
later with no conversation behind them. Any task might be picked up by
either side. So the plan carries two things:

1. **The decisions**: which files, which names and signatures, which
   values from the spec, which tests prove each task.
2. **The reasoning**: why the work is in this order, what each task
   unlocks, and what to watch for. This is what lets a person drive a
   task with understanding instead of transcribing it.

Explaining is encouraged. Padding isn't. Every sentence should either
decide something or explain a decision or the order. Write code bodies
only where the plan has to fix them (an algorithm the tests don't pin
down, exact copy the spec requires). Otherwise leave the body to whoever
drives. Writing it into the plan takes away the half of the work that
belongs to them.

The same goes for tests. **In pairing mode, list test cases, not test
code**: the test's name, the behavior in one line, and the exact values
the design pins ("`test_finish_twice_keeps_first_date`: finishing a done
book leaves `finished` unchanged and returns `changed=False`"). Writing
the test is where the design thinking happens. Pre-written tests turn
the person at the keyboard into a typist and make ping-pong TDD
pointless. Write a test out in full only when the test itself is the
hard part: a crash simulation, a tricky fixture, a subprocess call with
a specific environment. In **agent-heavy** mode, full test code is fine
where it pins behavior more precisely than a sentence would.

The plan never says who drives a task. That's decided at the keyboard.

**Save to:** `docs/plans/YYYY-MM-DD-<feature>-plan.md`, next to the
design doc. User preferences override this. Don't commit unless asked.

## Before writing tasks

**Scope check.** If the design covers several independent subsystems,
suggest one plan per subsystem. Each plan should produce working,
testable software on its own.

**File structure.** Map which files will be created or changed and what
each one is responsible for. Give each file one clear job and prefer
small, focused files. Files that change together live together. In an
existing codebase, follow its patterns.

## Task sizing (depends on the work split)

A task is the smallest unit that has its own test cycle and is worth a
review on its own. Fold setup, config and docs into the task whose
deliverable needs them.

- **Pairing (default):** size each task for one sitting, roughly 15–60
  minutes for a person. A natural place to swap drivers or stop for the
  day should fall between tasks, not inside one.
- **Agent-heavy:** tasks can be larger. Group them into **milestones**,
  each ending in something the human can try or review. Check-ins happen
  at milestone boundaries.

Every task runs on the same rhythm: write the failing tests, see them
fail, implement, see them pass, commit. The plan states that rhythm
once, in the header (How Each Task Runs), and tasks don't repeat it.
Each task gives only what's specific to it: the tests, the signatures,
the red message to expect, and the command that proves it's done.

## Plan header

Every plan starts with this:

```markdown
# [Feature Name] Implementation Plan

**Goal:** [One sentence on what this builds]
**Design:** [path to the design doc]
**Work split:** pairing | agent-heavy
**Architecture:** [2–3 sentences]
**Tech stack:** [key technologies and libraries]

## Decisions to Confirm

[Every call you made where the design was silent, in one list, one line
each: the decision and a few words of why. For example, "`finish` on a
`want` book goes straight to `done`: skipping `reading` is common." The
human should be able to skim this in 30 seconds and approve or overturn
each item before work starts. Tasks refer back here ("see Decisions #3")
instead of re-arguing a call inline. Leave the section out if you made
no calls.]

## How Each Task Runs

[State the rhythm once, with the project's real commands, e.g.:
1. Write the task's tests. 2. Run `python -m pytest <file> -v` and
confirm each fails with the message the task gives. 3. Implement the
listed signatures. 4. Run the task's Done-when command and confirm it
passes. 5. Commit, message `<task name>`.
Add anything that holds for every task: where tests run from, how the
repo is set up, what a commit includes.]

## Order of Work

[A numbered list of every task, one line each: the task name and why it
comes at this point, e.g. "3. Parser: everything after this consumes its
output, and its tests pin the data shape early." Then a line or two on
the overall logic of the order (risk first? thinnest end-to-end slice
first?). Also note which tasks could swap or run side by side, and where
the natural stopping points are. Someone reading only this section
should understand the shape of the whole job.

In pairing mode, also flag a few **good ping-pong tasks**: ones where
the tests and the code split cleanly, so one person can write the tests
and the other make them pass. Say why each fits, never who takes which
half.]

## Global Constraints

[The design's project-wide requirements (version floors, dependency
limits, naming and copy rules, platform requirements), one line each,
with exact values copied from the design. Every task implicitly includes
these.]

## Review Focus

[The up to five inputs or failure modes that the design implies but no
task's tests cover, and that are most likely to bite a real user. One
line each: the input or condition and what a reasonable person would
expect to happen, most likely first. The design's silence on an input
doesn't mean it may break the program. Then add a test for each line to
the task that owns that code.]

---
```

## Task structure

````markdown
### Task N: [Component Name]

**Why now:** [What this task unlocks or de-risks, and why it comes
before the next ones. 1–3 sentences.]
**Depends on:** [Task numbers, or "nothing"]
**Done when:** [The observable result: tests passing, a command's
output, something you can click.]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py`
- Test: `tests/exact/path/to/test_file.py`

**Interfaces:**
- Consumes: [what this uses from earlier tasks: exact signatures]
- Produces: [what later tasks rely on: exact names, parameter and
  return types]

**Notes for whoever drives:** [Optional. The gotchas, the tempting wrong
approach and why it's wrong, the part of the codebase to read first.
Leave it out if there's nothing real to say.]

**Ping-pong:** [Optional, pairing mode only. One line on how the task
splits for ping-pong TDD if it does, e.g. "the six cases are
independent; trade after each". Leave it out otherwise.]

- [ ] **Tests** (`tests/path/test_file.py`):
  - `test_specific_behavior`: `function(input)` returns `expected`.
  - `test_edge_case`: an empty list gives `0`, not an error.

  Red: `ImportError: cannot import name 'function'`

  (Pairing mode: one-line cases like these. Agent-heavy, or when the
  test itself is the hard part: the test as code.)

- [ ] **Implement** `function(input: InputType) -> ResultType` in
  `exact/path/to/file.py`. [One line on the approach when the signature
  and tests leave a real choice, and why.]

- [ ] **Done:** `python -m pytest tests/path/test_file.py -v` passes. Commit.

[The checkboxes are what you tick as you go. Add a step only for work
outside the rhythm, such as a manual check or a migration.]
````

## What a step contains

A step is done when the person or agent driving can write exactly one
reasonable thing from it.

- **Test step:** the test's name and what it asserts, with the design's
  exact values. A one-line case in pairing mode; code when the test is
  the hard part or the split is agent-heavy (see Who it's for).
- **Code step:** the exact signature, the file, and any values the design
  pins. The driver writes the body.
- **Verification step:** the command and the output that means it passed.
- **Reference to another task:** point at that task's Interfaces block.
  Don't repeat its code.

Lines that decide nothing ("TBD", "handle edge cases", "add appropriate
validation", a type no task defines) are gaps. Fix them.

## Self-review

After writing the whole plan, reread the design with fresh eyes and
check:

1. **Coverage:** every requirement in the design maps to a task. Add
   tasks for any gaps.
2. **Order:** read only the Order of Work section. Does the sequence make
   sense on its own? Does every "Depends on" point backwards, never
   forwards? Is each "Why now" a real reason and not a restatement of the
   task name?
3. **Steps:** each step lets the driver write exactly one reasonable
   thing. No empty lines, and no function bodies the signature and tests
   already determine.
4. **Consistency:** names, types and signatures match across tasks
   (`clearLayers()` in Task 3 vs `clearFullLayers()` in Task 7 is a bug).
5. **Decisions in one place:** every call you made where the design was
   silent is in Decisions to Confirm, and no task argues a call that
   isn't listed there.
6. **No repeated rhythm:** tasks don't restate the test, fail, implement,
   pass, commit cycle that How Each Task Runs already covers.
7. **Review Focus:** each listed failure mode has its test added to an
   owning task. An empty section means you checked and found none.
8. **Red really is red.** For every Red line (the failure a task expects), picture the
   code as it stands at that point in the plan. Would the test actually
   fail, and for the reason the step gives? A test that's already green,
   or red for some other reason (a missing fixture, a typo), stalls the
   session while people work out why. Adjust the test or the expected
   message.
9. **Every command runs.** For every command a step tells someone to run
   (a test command, a smoke test, `myapp --help`), check that it works at
   that point: the entry point exists by then, the module it imports has
   been created, and it runs from where the step says (repo root,
   subprocess `cwd`, `PYTHONPATH`). Plans most often break on a command
   the plan assumes but no task sets up.
10. **Proportion:** the prose should explain decisions and order. If code
   blocks are most of the document, swap bodies for signatures, and, in
   pairing mode, test code for test cases.

Fix what you find inline and move on.

## Handing it over

Link the plan and ask them to review it: "Plan saved to
`docs/plans/<file>.md`. The Order of Work section up top gives the
shape. Does this capture what you want?" Once they approve, follow the
Handoff section in SKILL.md.

The plan is a living document. Tick checkboxes as tasks finish. When
reality changes the plan, edit it and leave a short dated note on what
changed and why, so the file stays a true record for whoever opens it
next.
