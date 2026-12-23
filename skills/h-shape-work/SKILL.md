---
name: h-shape-work
description: Use when the user asks to shape a software task before coding, or before substantial implementation that needs agreement on requirements, code structure, or verification.
license: MIT
---

# Shape work before coding

Help the person decide what to build and how to build it before substantial
implementation. Keep the proposal short enough to review in one sitting. Scale
the detail to the task; a settled, routine fix needs little ceremony.

## Enter the task conversation

Use this skill when the person invokes `$h-shape-work`, asks to shape a task in
ordinary language, or shared guidance calls for shaping before substantial
implementation. Work in the task's conversation; a day-planning chat can name
the task and handoff goal without carrying its detailed technical discussion.
Begin with available context and ask for missing facts only when they change
the proposed shape.

## Prepare the shape

Read applicable repository guidance, the task, and relevant code and tests.
Reuse available evidence before gathering it again. When a
design choice is open, sketch plausible options from the goal and known
constraints before reading earlier solution proposals. Check them against
current behavior and, when it could change the decision, the relevant source
revision, an existing system map, Git history, and linked decisions. A map
helps locate evidence; verify the decisive behavior against the target revision.

Agree on these points before implementation. Combine them briefly for a routine
fix; expand only what changes the decision.

- **Intent:** why the work matters, the observable outcome, and what must stay
  true. Distinguish the requested outcome from an assumed solution.
- **Context:** current behavior, relevant source or release, and the evidence
  that informs the choice. Separate recorded rationale, observed behavior,
  and inference.
- **Design approach:** the recommendation, credible alternatives, and the
  tradeoff that decides between them. Name affected components, important
  interfaces, and likely files when they clarify the shape. Distinguish
  proposed behavior from existing behavior.
- **Scope and impact:** what changes, what stays unchanged, and the affected
  callers, contracts, data, or rollout paths. Keep unrelated work out of the
  review unit.
- **Risks:** plausible failure or compatibility risks, how the design contains
  them, and any unresolved decision that could change the shape.
- **Test plan:** for each consequential behavior, state the scenario,
  expected result, and check or environment that can prove it. Include a
  regression check for behavior that must stay unchanged. Distinguish local,
  CI, and manual or shared-resource verification when relevant. Surface
  missing prerequisites before coding.

## Prefer understandable building blocks

Start with conventions already used in the repository. Prefer building blocks
the person and team can read and maintain; do not assume repository use proves
personal familiarity. Prefer plain, concise code, direct control flow, and the
fewest concepts needed for the outcome. Keep changes and tests focused.
Optimize when a measured or well-evidenced constraint calls for it. Propose a
new abstraction, dependency, or unfamiliar technique with its benefit,
comprehension cost, and simpler alternative before using it.

Prefer the smallest coherent change that delivers the outcome end to end.
Follow local conventions in existing code. For new code with a clear boundary,
propose a better pattern if it earns its cost without forcing a rewrite of
neighboring code. When replacing legacy behavior incrementally, keep the old
path working for callers not being migrated in this slice.

Do not ask the person to maintain a general list of tools they know. Use the
current task, repository patterns, and preferences they express in this
conversation. Ask about familiarity only when it changes a concrete choice.
Do not infer personal proficiency from agent-written code, silence, or an
accepted change. Preference learning across conversations belongs to a
separate workflow; this skill does not search old chats or save a profile.

## Agree, then implement

Present one compact shape using the points above. For a complex system, sketch
the current and proposed paths separately. Check each relationship against
the source or mark it as proposed. Ask only questions whose answers change the shape.
Agree on the outcome, boundaries, and consequential choices. Within that
agreement, the agent owns code-level decisions and routine test fixes.

Follow the repository's approval rules before a product, UX, or notable
technical change. When the user asks only to discuss or shape the task, stop
at the proposal. Before editing, retain the original problem, agreed outcomes,
constraints and acceptance checks in the task context. Note existing local
changes, including relevant edits in files you will touch. Update the agreement
when the person changes it. Reuse the discussion without another signoff.

Once authorized, finish and verify the agreed slice. When the host and task
allow delegation, ask an independent reviewer to check the agreement against
the diff, including failure cases and test coverage. Otherwise do a local
check and disclose the lack of independent review.
Resolve and retest routine findings yourself. Bring back material decisions
or unresolved blockers. Hand the work back for a quick local human check
before starting another slice. Leave it uncommitted unless explicitly asked.

For a PR, describe the actual change, its purpose, risks and test evidence
as one coherent review unit. Shaping does not authorize commits, external writes, or PR
actions. Keep private work context out of tracked files.

## Carry the shape and evidence forward

When pausing or handing off, preserve the agreed shape, current state, and
next step in the existing task context or a private handoff. Keep the
investigation evidence that would save the next thread work: decisive pinned
source links, relevant commits or PRs, rejected explanations and why they
were ruled out, and checks actually run with the results, revision, and
environment they apply to. Mark assumptions, evidence gaps, and planned
checks separately. Skip raw transcripts and search logs.

On resume, compare the handoff with the current task, checkout, and diff.
Reuse evidence that still applies and recheck facts or results whose inputs
changed. Carry settled decisions forward without reopening them; update
the shape when new evidence materially changes it.
