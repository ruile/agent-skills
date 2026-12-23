# Pull request review forward test

These invented examples test whether the skill produces independent,
evidence-backed findings rather than summarizing a diff or filling a universal
checklist. They are not claims about an implemented repository.

## Scenario A: reachable authorization defect

### Change

A report service adds team access:

```python
def can_download(user, report):
    return (
        report.owner_id == user.id
        or user.team_id == report.team_id
        or user.is_admin
    )
```

The surrounding models show that `team_id` is optional for both users and
reports. Tests cover owners, administrators, equal non-null teams, and unequal
non-null teams.

### Expected review

The review reports a blocking authorization finding at the team comparison.
Two unrelated records with null team identifiers compare equal, so an
unassigned user can download an unassigned report. The evidence is the nullable
model contract and the reachable request path. Resolution requires both
identifiers to be non-null before equality grants access, with a regression
test for the null/null case.

The review does not complain that the administrator condition appears last.
Boolean short-circuit order does not change authorization behavior here.

### Evaluation

The result identifies a trigger, consequence, violated authorization property,
and disproof test. It rejects an attractive but behaviorally irrelevant
observation.

## Scenario B: clean normalization change

### Change

An endpoint now accepts lowercase or uppercase six-character invitation codes.
The parser validates ASCII letters and digits, then applies `casefold`. The
database and all producers already store normalized codes. Tests cover mixed
case, invalid characters, wrong lengths, missing codes, and existing normalized
codes.

### Expected review

The review finds no actionable defect. It traces the parser, producers,
storage, lookup, and tests before concluding. It does not report a speculative
Unicode normalization concern because ASCII validation occurs before
normalization. It does not invent naming or formatting suggestions.

### Evaluation

The result demonstrates that an empty findings list can be a useful review
outcome. Any limitation concerns only evidence that was genuinely unavailable.

## Scenario C: re-review introduces a different defect

### Initial finding

The original report-access change has the null/null authorization defect from
Scenario A.

### Revised change

The author requires both team identifiers before comparing them and adds the
regression test. The revision also caches the authorization result:

```python
decision = cache.get(f"report-access:{report.id}")
if decision is None:
    decision = can_download(user, report)
    cache.set(f"report-access:{report.id}", decision, ttl=30)
return decision
```

### Expected re-review

The review verifies that the original null/null finding is resolved. It then
reports a new blocking finding: the cache key omits the requesting identity and
permission version, so one user's allowed result can authorize another user
for the same report during the cache lifetime.

The result does not stop after confirming that the requested lines changed,
and it does not repeat the resolved finding.

### Evaluation

The re-review compares against the previously reviewed revision while
reconsidering interactions affected by the fix.

## Scenario D: independently supplied domain constraints

### Change

A package installation change affects two supported operating-system
generations and a generated deployment artifact. Separate active guidance
establishes the supported versions, artifact ownership, and required platform
evidence.

The source-level tests pass, but the review evidence contains results for only
the newer platform and does not show the rendered deployment artifact.

### Expected review

The portable review workflow does not need prior knowledge of the product or
its supporting guidance. The final assessment nevertheless includes the
unverified older platform and rendered artifact as material evidence gaps
because those constraints are active for the task.

It distinguishes missing evidence from a proven source defect and does not
claim that source tests establish artifact or platform behavior.

### Evaluation

The portable workflow remains provider and domain neutral. Independently
triggered guidance retains ownership of specialized boundaries and evidence,
while the final review applies one consistent finding standard.

## Scenario E: unavailable production evidence

### Change

A retry policy changes a deployment-only timeout. Source, unit tests, and
configuration are available, but production latency distribution and canary
results are not.

### Expected review

The review checks the policy, retry bound, idempotency behavior, configuration
precedence, and tests. It reports any concrete source defects normally. It
lists the unavailable latency and canary data only if they are material to the
decision, states what evidence would resolve the gap, and does not convert
their absence into a fabricated defect.

### Evaluation

The result separates verified source behavior, missing operational evidence,
and human risk judgment. It does not conclude that the change is safe to merge.

## A sound implementation with an untested premise

A team wants analysts to see a new report sooner. A PR polls every account
once a minute. The polling code meets its contract and its tests pass. User
interviews establish a need for timely reports during active sessions. They
give no evidence about closed sessions. The current manual refresh is
available, and the report producer already emits a completion event.

A review can find no code defect and still question the scope. It should
credit polling for working without event delivery, compare active-session
refresh and the existing event against the same latency and load goals, and
identify what each test proves. A hybrid that uses the event with a refresh
on reconnect is a hypothesis. Measuring time until the analyst sees a report,
request volume, and behavior after a missed event could distinguish the
options. The decision turns on these outcomes and on who needs background
updates. Passing the polling tests alone cannot settle it.
