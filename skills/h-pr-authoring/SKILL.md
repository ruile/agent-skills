---
name: h-pr-authoring
description: Use when planning, creating, or revising a PR for human review, including its scope, description, diagrams, and risks.
license: MIT
---

# Pull Request Authoring

Treat a pull request as a reviewable unit from conception to its latest
revision. Optimize for a reviewer's independent understanding and judgment, not
description length or template completion.

## Shape the review unit

Read repository guidance and inspect the relevant source, configuration,
history, and intended behavior. Identify the outcome and why it is needed, open
questions for the reviewer, scope, dependencies and safe intermediate states,
and risks and reversibility. Distinguish current behavior, observed results,
assumptions, and proposals.
When planning has established why, intent, scope, and a verification
plan, reuse that agreement. Update the PR account against the implemented
revision without reopening settled choices or copying the planning document.

Keep one coherent purpose. Separate unrelated refactoring, formatting,
generated churn, or behavior when that yields safer, independently reviewable
changes; do not split to meet a line or file limit. If the task contains
several independent outcomes, propose the boundaries and dependencies, and
once authorized, keep separate branches, commits, and pull requests aligned
with those boundaries.

## Preserve understanding during implementation

When new work appears, classify it as required for the outcome, a routine
supporting fix, or separate follow-up work, and raise a material scope change
before absorbing it. Keep commit history coherent where reviewers see it, and
state unavoidable coupling rather than disguising it. Update tests, decision
records, and documentation whose durable subject changed; do not leave lasting
system knowledge only in the description.

## Diagram the change

Every pull request description includes at least one Mermaid diagram. In change
mode, draw the result with removed paths dashed and labeled as removed. Mark
additions in green and removals in red, with text labels for both. Match any
numbered changes to the Approach text. Render the diagram with an available
Mermaid renderer before posting, or disclose when rendering was unavailable.
See the [worked examples](examples/forward-test.md).
Show what a reviewer would otherwise
reconstruct from the diff:

- component, ownership, execution, or trust boundaries;
- interactions, retries, concurrency, or ordering;
- lifecycle or persisted-state transitions;
- data creation, transformation, storage, or consumption;
- branching decisions and consequential alternatives; and
- current versus proposed structure.

Name concepts, not functions or files, unless they are interfaces. For a small
change, one change-mode diagram of the affected path is enough. For a larger
change, begin with a compact change-mode overview and add a numbered slice for
each consequential change. Put lasting architecture in the
owning documentation and link it from the description.

## Write the description

The diff and CI are evidence; the description is a concise path into them.
Inspect the final diff first, then write a concrete title describing the
resulting behavior. Cover these five information needs in order, compressing
overlap rather than filling a template:

1. **Reason:** the problem or reason and its practical consequence, with links to
   the ticket and related pull requests when useful.
2. **Intent:** the outcome the author sought, distinct from whether the change
   has been independently judged correct.
3. **Approach:** the human-level before-and-after behavior and the smallest
   useful change-mode Mermaid diagram, with any arrow meaning stated. Include a
   consequential design choice when the diff alone would obscure its reason.
4. **Scope and Impact:** changed behavior, interfaces, dependencies, rollout boundaries,
   and material risks or open questions. For several interface cases, use a
   before-and-after table comparing the same aspects in each row.
5. **Test approach and evidence.** Explain how a reviewer can tell whether
   the change addresses the original problem. Use the guidance below.

Use short paragraphs in this order; bold lead-ins can help when a paragraph
needs a label. Do not add five large headings or empty boilerplate. Keep the
description short enough to orient a reviewer in one sitting, while giving a
consequential change the space it needs. Do not add detailed code walkthroughs
or an agent evaluation; those belong to the diff and the independent review.
Avoid change maps, file lists, and out-of-scope or follow-up lists. Follow
required repository templates.

## Test approach and evidence

Start with the behavior most likely to fail. Describe the starting condition,
the action or failure introduced by the test, and the observable result it
checks. Explain which parts are real and which are simulated when that affects
confidence. A small fix may need only one sentence.

Link the most useful evidence beside each important claim. A committed test
shows what it asserts. A CI run on the current revision shows what executed.
A screenshot, recording, or trace can demonstrate a specific observed result.
Identify the build and relevant conditions for manual evidence. Prefer a
focused example over command logs, pass counts, or a list of suite names.

Let CI report live status. Avoid unverifiable local success claims. Check that
linked runs and artifacts still apply after a push. Flag stale, skipped, or
unavailable evidence when material. Say what remains unverified, why, and what
observation would close the gap. Keep planned checks distinct from results.

## Keep claims true

Check every sentence, table cell, and diagram against the final diff and the
code it calls. Avoid conclusions such as `safe to merge`, `fully verified`, or
`no risk`; merge status, approval count, and reviewer silence do not establish
correctness. After material revisions, update the description and diagrams.

## Preserve reviewer autonomy

Follow repository and user policy before selecting, requesting, or assigning
reviewers. Keep discussion about behavior, code, constraints, evidence, and
tradeoffs. Distinguish required changes from preferences, and state what
evidence would change a conclusion.

## Validate and open

When preparing the implementation for a PR, compare the final change with
the work independently reviewed before handoff. Reuse a current review.
If missing or stale, seek an independent check of the unreviewed changes and
their interactions against requirements, failure paths and test coverage.
Disclose any remaining review gap. A description-only edit does not require
another implementation review.

Reread the description as a reviewer unfamiliar with the implementation. They
should identify the reason, intent, changed shape, impact, verification scope,
and any open questions without guessing. Remove repeated diff or CI detail
that does not improve understanding.

Preparing content does not authorize commits, pushes, pull-request creation,
edits, comments, reviewer assignment, or publication. Obtain the required
authorization and follow repository and user rules for every external write.
When opening is authorized, preserve the human review checkpoint and do not
imply that automated checks constitute human approval.
