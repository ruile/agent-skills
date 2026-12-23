---
name: h-pr-review
description: Use after implementation and testing for independent local review, or to review a PR, merge request, branch, commit range, patch, or working diff for actionable defects.
license: MIT
---

# Pull Request Review

Review the exact proposed revision as an independent quality assessment. The
goal is actionable evidence about the change, not approval volume, comment
count, or a summary of the diff.

For a delegated [implementation review](references/implementation-review.md),
apply the investigation and validation standards below and return only the
short handoff to the implementing agent. For PR reviews in chat,
including automatic reviews, use the full briefing below. Posting always
requires the explicit authorization described below.

## Establish the review target

Identify the repository, base, head, merge base, and previously reviewed
revision when re-reviewing. Read repository guidance and obtain the intended
behavior from the request, description, linked requirement, and durable
documentation. Treat those statements as claims to check against source and
configuration.

Keep the assessment read-only by default and return it to the user in chat.
Do not submit a review decision, approve, request changes, dismiss feedback,
assign reviewers, merge, or otherwise mutate the pull request or merge request
except for the pending-review path below.

### Optional GitHub pending review

When the user explicitly asks to post the review to GitHub and approves the
exact payload, create a **pending** (unsubmitted) review on that pull request:

1. Give each finding one home. Put a finding inline if it can be anchored to
   the relevant line in the reviewed diff. Use the review body for findings
   or decision-relevant questions without a useful inline anchor. Never
   repeat an inline finding in the body or paste the reviewer briefing.
2. If there is nothing substantive to add beyond the inline findings,
   default the body to `A few comments inline.` Use `One comment inline.`
   for a single finding.
3. Keep inline comments to one finding, usually one to three sentences. Label
   severity (`Blocking`, `Important`, or `Suggestion`) separately from the
   subject: `Intent` for the outcome, `Approach` for the design or contract,
   and `Code` for the implementation. State the concrete trigger and
   consequence, then what needs to change or be verified. Link evidence when
   the anchored line alone doesn't establish the claim. Keep the fuller
   reasoning in the reviewer briefing.
4. Show the user the exact body and inline comments, including their anchors,
   as one payload. Post only after they approve it. Verify the reviewed head
   is still current before posting; recheck and preview any changed payload.
5. Create the review through the Pull Request Reviews API (for example
   `gh api`) at the reviewed SHA and omit `event` to create a `PENDING`
   review. Do not use `gh pr review`, which submits immediately.
6. After creating the pending review, stop. Do not submit it as Comment,
   Approve, or Request changes. The human finishes or discards it in GitHub.

Example inline comments for an illustrative change:

> **Blocking · Approach:** Cleanup failure now returns a nonzero exit to
> existing callers, which changes the default contract. Return the failure
> exit only when the caller uses strict mode.

> **Important · Code:** An empty response raises here before the fallback
> runs. Check for an empty response before reading its first item.

If the host is not GitHub, the pending-review path does not apply. Provide
copyable findings instead. Never equate an agent review with human review.

## Form an independent model

Inspect the complete diff and the relevant surrounding implementation, callers,
tests, configuration, generated inputs, contracts, and history. Trace changed
values and control flow across file and repository boundaries when correctness
depends on them. Match source, dependencies, and configuration to the target
revision and deployed version where relevant.

Form candidate findings before reading existing human or automated review
comments. Then inspect prior discussion, checks, and bot output to find
unresolved concerns, changed assumptions, and evidence that confirms or
disproves the independent assessment. Do not inherit another reviewer's
conclusion without checking it.

## Review according to consequence

Start with the outcome and architecture, then inspect details. Apply the
relevant concerns rather than filling a universal checklist:

- behavior, requirements, invariants, and boundary cases;
- interfaces, compatibility, persisted data, and downstream consumers;
- failure, retry, timeout, cleanup, concurrency, and resource behavior;
- authentication, authorization, untrusted input, secrets, and privacy;
- test assertions, negative cases, integration boundaries, and false
  confidence from mocks or coverage;
- deployment order, observability, partial rollout, rollback, and forward
  recovery; and
- unnecessary complexity, ownership, duplication, and durable explanation.

Risk follows blast radius, irreversibility, trust and data boundaries, and
uncertainty, not changed-line count. A small permissions or schema change can
deserve more scrutiny than a large mechanical diff.

## Validate every finding

Before reporting a defect:

1. Show that the change introduces or materially exposes it.
2. Trace a reachable trigger under supported conditions.
3. Identify the violated requirement, contract, invariant, or safety property.
4. Search for guards, callers, tests, configuration, or deployment behavior
   that disprove it.
5. State the concrete consequence and a bounded condition for resolution.

Do not report speculation, personal style, unrelated existing debt, or a
theoretical issue without a plausible execution path. Put material uncertainty
that source cannot resolve under questions or evidence gaps, not findings.
Prefer no finding to a low-confidence accusation.

For a re-review, compare with the previously reviewed revision, verify each
claimed resolution, and reconsider interactions affected by the new changes.
Approval or checks on an older revision are not evidence about the current one.

## Prepare the reviewer briefing

Help the reviewer understand the exact revision before comparing judgments.
Use these seven sections in order for a PR review in chat:

1. **Reason.** Give the sourced problem or reason for the work.
2. **Intent.** Attribute the intended outcome to the
   author or requirement; do not imply it was achieved.
3. **Approach.** Explain the before-and-after behavior
   in human terms. Use a small Mermaid trace when it makes a relationship or
   path easier to understand. Trace the arrows against the source. Use
   a flowchart for branching or a sequence for timing. Render the diagram
   locally when possible and disclose any unverified diagram.
4. **Scope and Impact.** Trace affected behavior, callers,
   dependencies, contracts, rollout boundaries, and possible regression
   surfaces. Distinguish observed reach, inference, and unknowns.
5. **Test.** Separate author-reported checks, observed CI,
   and tests actually run by the agent. Map them to behavior and name material
   gaps. Only claim execution where there is direct evidence.
6. **Implementation.** Explain consequential code paths, patterns,
   and edge conditions with narrow source links.
7. **Evaluation.** Judge the proposal as a whole using the evidence in the
   first six sections. Give the human reviewer a bounded recommendation and
   identify the evidence that would change it.

Sections 1 through 6 are an evidence-based explanation, without suggestions,
defect verdicts, or a recommendation. Label an inference or a guess as such.
Place judgment in section 7.

In section 7, test the reasoning from problem to implementation. For the
**reason**, ask who experiences the problem and what establishes its cost.
For **intent**, ask whether success would actually address that problem and
how a user would recognize it. For **approach**, compare how credible options
achieve that outcome. For **scope and impact**, weigh the benefit against the
people affected, dependencies, rollout cost, and reversibility. For **tests**,
ask whether the evidence exercises the promised outcome and its material
failure paths. For **implementation**, judge whether the actual code delivers
the contract under supported conditions. Report the judgments that bear on
the decision, combining related dimensions in proportion to the change.

For a consequential choice, give the strongest practical alternative a fair
comparison. Consider keeping the current behavior, reusing an established
practice, or testing a novel approach that could materially improve the
outcome. Compare the same user task under the same constraints. Explain
where each option wins or fails and why the proposed choice might still be
preferable. Ground a claim of best practice in applicable primary guidance or
observed results. Label a novel option as a hypothesis and name the smallest
observation or experiment that could distinguish it. Seek evidence against
your own preferred option as well as the author's. Keep design tradeoffs and
unproven premises distinct from validated defects. A routine fix can warrant
a one-sentence judgment.

Within section 7, order findings by consequence. For each finding include:

- `Blocking`, `Important`, or `Suggestion`;
- a specific title and the narrowest useful file and line;
- the triggering conditions and observable consequence;
- the evidence and violated expectation; and
- the required resolution or verification.

Use `Blocking` only when the change would plausibly violate correctness,
security, data integrity, compatibility, or safe operation. Use `Important`
for substantive issues that should be addressed but do not justify stopping
the change as presented. Use `Suggestion` sparingly for a concrete,
non-blocking improvement.

After findings, list only questions that affect the review decision and
material areas that could not be verified. State what evidence would resolve
each gap. If there are no actionable defects, say so directly and retain any
material judgment about the proposal or alternatives; do not invent suggestions to make the review look
useful. Do not run PR code automatically as part of background preparation.

Never conclude that a change is safe to merge, fully verified, or human
approved. An agent review informs the human checkpoint; it does not replace it.

See the [worked examples](examples/forward-test.md).
