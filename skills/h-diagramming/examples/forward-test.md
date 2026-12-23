# Diagramming skill forward test

These two invented systems test the skill's cross-view IDs and Mermaid grammar.
They are examples, not claims about an implemented product. Gray means familiar
context; blue means newly explained in the current view. Appearance depends on
the Mermaid version, host, and light or dark theme.

## Scenario A: webhook delivery

Question: How does a billing event reach a partner, and what happens when the
delivery attempt fails? The API and event store are familiar; the delivery
worker and partner endpoint are introduced here.

### A1 Architecture overview

The arrows identify direct request or recording relationships. They do not
promise an execution order. `②` is the exchange expanded next.

```mermaid
---
config:
  look: classic
---
flowchart LR
    subgraph Platform[Billing platform]
        Api[C1 Billing API]
        Store[C2 Event store]
        Worker[C3 Delivery worker]
    end
    subgraph Partner[Partner system]
        Endpoint[C4 Webhook endpoint]
    end
    Api -->|① Store event| Store
    Worker -->|② Deliver webhook| Endpoint
    Worker -->|③ Record outcome| Store
    style Platform fill:#8080801a
    style Partner fill:#8080801a
    style Worker stroke:#3b82f6,stroke-width:3px
    style Endpoint stroke:#3b82f6,stroke-width:3px
```

### A2 ② Deliver webhook close-up

Expands `②` in A1. Entry: the worker has claimed a pending event. Input:
destination and payload. Outcome: the endpoint's response and a stored delivery
result. Continuation: the event enters a delivered or retry state. `C5` is a
newly visible internal store. Numbers are local to this diagram.

```mermaid
---
config:
  look: classic
---
sequenceDiagram
    box rgba(128,128,128,0.10) Billing platform
        participant Store as C2 Event store
        participant Worker as C3 Delivery worker
    end
    box rgba(59,130,246,0.12) Billing secret storage
        participant Secrets as C5 Signing key store
    end
    box rgba(128,128,128,0.10) Partner system
        participant Endpoint as C4 Webhook endpoint
    end
    rect rgba(59,130,246,0.12)
        Worker->>Secrets: ② 1 Read signing key
        Secrets-->>Worker: 2 Return key
        Worker->>Worker: 3 Sign payload
        Worker->>Endpoint: 4 Send event
        Endpoint-->>Worker: 5 Return result
        Worker->>Store: 6 Record result
    end
```

The sequence shows one attempt. The next view explains the outcomes; it does
not suggest that a failed attempt is immediately retried inside `②`.

### A3 Delivery state

This view answers whether the event is complete or needs another attempt.
Transitions describe status changes, not the full network exchange.

```mermaid
---
config:
  look: classic
---
stateDiagram-v2
    [*] --> Pending
    Pending --> Sending: Worker claims event
    Sending --> Delivered: Endpoint accepts
    Sending --> RetryDue: Endpoint fails and attempts remain
    Sending --> Abandoned: Endpoint fails at attempt limit
    RetryDue --> Sending: Retry time arrives
    Delivered --> [*]
    Abandoned --> [*]
```

## Scenario B: feature flag rollout

Question: When may a candidate flag be promoted? The rollout process is an
overview; `②` is the evaluation stage expanded into a sequence view.

### B1 Rollout decision overview

The numbered stages express order. The branches express mutually exclusive
decisions before the shared final stage.

```mermaid
---
config:
  look: classic
---
flowchart TB
    Prepare[① Prepare candidate] --> Observe[② Observe metrics]
    Observe --> Healthy{Metrics healthy}
    Healthy -->|Yes| Promote[Promote flag]
    Healthy -->|No| Pause[Pause rollout]
    Promote --> Finish[③ Record outcome]
    Pause --> Finish
    style Observe stroke:#3b82f6,stroke-width:3px
```

### B2 ② Observe metrics close-up

Expands `②` in B1. Entry: candidate traffic is active. Input: current rollout
and service metrics. Outcome: a health assessment returned to the rollout
controller. Continuation: promote or pause in B1. The monitoring service is
newly explained here.

```mermaid
---
config:
  look: classic
---
sequenceDiagram
    box rgba(128,128,128,0.10) Release control
        participant Rollout as C1 Rollout controller
    end
    box rgba(59,130,246,0.12) Observability
        participant Metrics as C2 Metrics service
    end
    rect rgba(59,130,246,0.12)
        Rollout->>Metrics: ② 1 Request health signals
        Metrics-->>Rollout: 2 Return recent measurements
        Rollout->>Rollout: 3 Compare with criteria
    end
```

The actual thresholds and decision window would be stated beside a diagram of
a real system. The local numbers in B2 have no relationship to `①` or `③`.
