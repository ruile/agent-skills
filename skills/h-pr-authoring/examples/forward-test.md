# Pull request authoring forward test

These invented examples test whether the skill adapts to the change instead of
filling a universal template. They are not claims about an implemented
repository.

## Scenario A: local bug fix

### Task

A profile endpoint returns an internal error when an optional avatar record was
deleted independently. The intended behavior is to return the profile without
an avatar.

### Conceptual review unit

- Outcome: a missing optional avatar no longer fails profile retrieval.
- Boundary: one lookup result and its regression test.
- Test plan: reproduce the missing-record case in the profile tests.
- Diagram decision: one small decision flowchart of the lookup path. The
  behavior is one local conditional, so further views would add nothing.

### Resulting pull request

**Title:** Return profiles when an optional avatar record is missing

````markdown
Profile retrieval returns an internal error when an optional avatar record has
been deleted. This breaks the endpoint's optional-avatar contract. The change
intends to return the profile without an avatar in that case.

The flowchart shows the lookup path. The missing-record branch no longer
returns an internal error; it returns the profile without an avatar.

```mermaid
---
config:
  look: classic
---
flowchart LR
    Request[Profile request]:::ctx --> Lookup{Avatar record found}:::ctx
    Lookup -->|yes| WithAvatar[Return profile with avatar]:::ctx
    Lookup -.->|removed| Failure[Return internal error]:::del
    Lookup -->|no| WithoutAvatar[Return profile without avatar]:::add
    linkStyle 2 stroke:#d1242f,stroke-width:2px,stroke-dasharray:5 4
    linkStyle 3 stroke:#1a7f37,stroke-width:2px
    classDef ctx fill:#eaeef2,stroke:#6e7781,color:#24292f
    classDef add fill:#dafbe1,stroke:#1a7f37,color:#1f2328
    classDef del fill:#ffebe9,stroke:#d1242f,color:#1f2328,stroke-dasharray:5 4
```

The profile endpoint returns 200 without an avatar where it previously returned
500. No other response changes.

**Test approach and evidence.** The profile regression test deletes the avatar
record, requests the profile, and checks for a 200 response with the original
profile fields and no avatar. The profile CI job runs this test.
````

### Evaluation

The description covers why, intent, approach, impact, and reviewable test
coverage without five headings or a local-run claim. It omits code paths and
out-of-scope lists because the diff shows them.

## Scenario B: bounded webhook retries

### Task

Webhook deliveries currently become terminal after any failed attempt. Add
bounded retries for transient failures while preserving immediate failure for
permanent client errors.

### Conceptual review unit

- Outcome: transient failures retry up to five times with bounded backoff.
- Open questions: whether the classification, state transitions, and
  deployment boundary preserve correct delivery behavior.
- Scope: retry policy, retry state, worker scheduling, tests, and durable
  webhook documentation.
- Dependency: additive database fields must be accepted by both old and new
  application versions during rollout.
- Test plan: policy tests, worker tests, migration compatibility test, and
  an injected-failure simulation.
- Diagram decision: show the consequential retry path in one flowchart; keep
  the full durable lifecycle in the owning documentation.

The migration and worker behavior form one review unit in this example because
the schema is additive, both application versions tolerate it, and neither
piece delivers useful behavior independently. A repository requiring separate
schema deployment would instead use two dependent pull requests and record
their safe intermediate state.

### Resulting pull request

**Title:** Retry transient webhook failures with bounded backoff

````markdown
A brief receiver outage currently makes a webhook delivery terminal after one
failed attempt. This change intends to retry transient failures up to five
times with bounded backoff, while permanent client errors still fail
immediately.

The flowchart shows the delivery path after a failed attempt. Arrows show the
next action; the return arrow represents a later retry. A failed attempt no
longer goes straight to a terminal outcome: `①` classifies it, and `②`
schedules a bounded retry.

```mermaid
---
config:
  look: classic
---
flowchart LR
    Send[Send delivery]:::ctx
    Terminal[Record outcome]:::ctx
    Result{① Transient failure}:::add
    Limit{Attempts remain}:::add
    Retry[② Schedule bounded retry]:::add
    Exhausted[Record exhausted outcome]:::add
    Send -.->|removed| Terminal
    Send -->|failed| Result
    Result -->|no| Terminal
    Result -->|yes| Limit
    Limit -->|yes| Retry
    Limit -->|no| Exhausted
    Retry --> Send
    linkStyle 0 stroke:#d1242f,stroke-width:2px,stroke-dasharray:5 4
    linkStyle 1,2,3,4,5,6 stroke:#1a7f37,stroke-width:2px
    classDef ctx fill:#eaeef2,stroke:#6e7781,color:#24292f
    classDef add fill:#dafbe1,stroke:#1a7f37,color:#1f2328
```

Deliveries gain an attempt count and a next-attempt time. The migration is
additive: old and new application versions tolerate the fields, and rollback
leaves two unused columns. A receiver that processes a request and then times
out may receive a duplicate; the unchanged idempotency key supports
receiver-side deduplication.

**Test approach and evidence.** The worker tests inject a timeout, advance
the clock, and check the next attempt time and unchanged idempotency key.
Repeated timeouts stop after the initial attempt and five retries. A permanent
client error schedules no retry. The migration test exercises old and new workers against the
upgraded schema. CI runs both suites.

The simulated receiver cannot establish whether a real receiver processes a
delivery twice. Confirm that case by recording the receiver's side effects
when the first acknowledgement is lost and the same key arrives again.
````

### Evaluation

The description moves through why, intent, approach, impact, and verification
in concise paragraphs. One diagram explains the consequential path. It names a
material evidence gap without a local-run claim, code walkthrough, or agent
verdict. The full delivery lifecycle remains in the owning documentation.
