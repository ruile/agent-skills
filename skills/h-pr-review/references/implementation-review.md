# Independent implementation review

## Implementing agent

When delegation is permitted, request an independent review after testing
and before reporting completion or committing. Use a new reviewer session
without parent history. Prefer read-only tools where they allow the necessary inspection.
If isolation is unavailable, verify locally and disclose the missing
independent review. Never count self-review as independent.

Send only the following brief and instructions to read the applicable
repository guidance, [review instructions](../SKILL.md), and reviewer
section below. Include the text if the child cannot
access these files. Keep the conversation, implementation rationale,
author conclusions and prior findings out of the initial brief.

- **Problem and outcome.** Use the original request and agreed updates.
  For a routine fix, the request and existing contract can suffice.
- **Requirements.** Include acceptance scenarios, behavior to preserve,
  explicit exclusions and binding design decisions. Flag missing context.
- **Target.** Identify the repository, starting revision, relevant local
  changes and any pre-existing work, including overlapping edits. Include
  staged, unstaged and new files in scope. Supply the relevant diff and
  file contents if the child lacks Git access.

## Reviewer

Inspect and report only. Leave edits, test execution, commits and external
actions to the implementing agent. Do not delegate again.

1. Derive the expected behavior from the brief and existing contracts before
   reading the change. Trace each requirement through the implementation
   and test assertions. Identify omissions and unintended behavior.
2. Look for reachable defects and regressions even when every requirement
   appears satisfied. Follow the affected callers and failure paths.
   Apply the finding validation in [the review skill](../SKILL.md).

Return the target inspected, requirement gaps, validated defects and
material unknowns. For each finding give severity, location, trigger,
consequence and evidence. Say when you found none. If the target changed
or unrelated edits cannot be separated, identify what remains unverified.

## Implementing agent after review

Check findings against the source. Fix and retest confirmed issues within
scope. Reuse the reviewer to verify fixes and affected interactions.
If the agreement or scope materially changes, reassess against the updated
brief. Surface unresolved decisions or blockers rather than cycling through
identical reviews.

Check that the reviewed changes still match the work being handed back.
Summarize the result, checks, independent review status and remaining gaps
for the human. Do not stage or commit just to run review.
