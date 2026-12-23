---
name: h-issue-authoring
description: Use when drafting, opening, or revising a GitHub issue to explain a bug, usability gap, feature need, or engineering decision.
license: MIT
---

# Issue authoring

Help an engineer unfamiliar with the discussion understand what happens, why it
matters to users, and what remains undecided. The problem should stand on its
own if every proposed solution is removed.

## Establish the problem

- Check for an existing issue and read its latest body and relevant comments.
  Preserve human edits, decisions, evidence, and unresolved questions. Follow
  the repository's issue template when present.
- Title the issue with the affected behavior and consequence. Open with one
  concrete scenario. Write in a neutral engineering voice. Name the actor,
  action, and result. Avoid first-person narration, invented user quotes, and
  claims about how often users are confused without evidence.
- Verify the behavior against the relevant revision, configuration, tests, or
  reproduction. Link the introducing PR or commit when a change explains the
  problem. Say what changed, how significant it is, and which older paths still
  exist. Distinguish observed results, behavior inferred from code, suspected
  causes, and unverified conditions.

## Show where expectations diverge

Trace the same action through the relevant paths. Explain which component owns
the state, what it copies or references, and the user-visible result. For a
reproducible bug, give the smallest setup and steps that expose it. For a
feature request, show where the current workflow breaks down.

Draw a compact Mermaid flowchart of current behavior near the problem.
Label each branch and outcome, and check the arrows against the evidence.
For verified comparisons, label the old and new paths explicitly. Keep
hypothetical proposals separate. Render locally when possible and identify
any unchecked diagram.
For a simple report, one short flow is enough.

When outcomes differ by device, version, file type, permission, or connectivity,
compare equivalent starting states in a table. For example, after deleting the
same shared file, can each device still open it? Distinguish the surviving
Library entry, readable file, and ability to sync. Include unaffected cases
when they clarify scope.

Explain what the interface or documented contract leads a user to expect and
what they actually see. State the practical risk, such as editing the wrong
copy or losing offline access. Label plausible expectations as such. If the
contract is unsettled, ask the precise question that would resolve it.

## Keep decisions separate

For an established requirement, give observable acceptance criteria. For an
open decision, identify what needs agreement. When comparisons help, cite
primary documentation for relevant products and compare the same operation.
An example illustrates a possible expectation, not an industry consensus.

When options are requested or useful for discussion, put them last. Respect a
problem-only brief. Compare each viable approach against the same scenario,
including user impact, tradeoffs, and unresolved risks. Diagram alternatives
when ownership or data flow changes. Keep recommendations separate and give
one only when requested. Attribute preferences accurately and leave undecided
choices open.

Before publishing, check that the title, examples, diagrams, and evidence
agree. Remove private data. Drafting does not authorize posting, editing,
tagging, assigning, or closing an issue.
