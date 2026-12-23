# Linked overviews and a ② close-up

## Rules

For a multi-view explanation, start with a compact overview. Assign `C1`, `C2`
and so on to components that recur across views. Mark an overview
relationship, exchange, or ordered stage that a close-up or prose bullet
explains with a circled number, `①` to `⑳`. Keep these identities distinct from
local message numbers. A single diagram need not have reference IDs, but a
numbered part should match a numbered prose bullet.

Label each close-up with the exact overview number it expands, such as `②
Reserve stock`, and link back to the overview when the format supports it.
State its entry, inputs, outcome, and continuation where applicable. Preserve
the names and IDs of participants appearing in both views. A `②` overview
exchange may expand into several local messages, including a response; do not
give each local message a new circled number. If the overview order changes,
update its numbers and all references together. Do not reuse an old number for
a different meaning. Teach one manageable part at a time and reconnect it to the
overview when the explanation grows.

### Identities and ordering

| Visible label | Meaning | Persistence |
| --- | --- | --- |
| `C2` | The same component or participant | Reuse across every view showing it |
| `②` | An overview relationship, exchange, stage, or change that a close-up, slice, or prose bullet explains | Repeat in the close-up or slice heading, its entry, and the matching bullet |
| `1`, `2`, `3` | Local order inside one close-up | Do not treat as cross-view identity |

A circled number marks one thing in an overview that is explained elsewhere.
In a sequence overview, it can represent an exchange that expands into
multiple messages, including its result. In a structural overview, it can
identify an important connection whose runtime behavior is explained later.
In a process overview, it can mark an ordered stage. In a change overview, it
marks a change that a slice or bullet describes. Keep its endpoints and meaning
consistent. Number only what is explained elsewhere, and avoid giving one thing
two labels merely to fill a scheme. Use `①` to `⑳`; split a guide that needs
more.

Use a short purpose beside a number, such as `② Reserve stock`. Do not replace
the purpose with the number. Keep numbers and `C` IDs unique within one guide,
retain gaps when a view omits known components, and update cross-references
when the overview changes. Do not reuse a number or ID for a different object or
exchange. Local message numbers may be renumbered without changing `②`; an
overview reorder requires reviewing the circled numbers and every reference to
them. Do not imply a total order for concurrent branches.

In a set of views, keep the same participant names and relative ordering where
Mermaid permits. Place an expanded ID in the Markdown heading as well as the
diagram when useful; link the heading from the overview's adjacent prose. State
what enters and exits the close-up. A new internal component may appear there,
but identify where it belongs relative to the overview boundary.

## Example

This illustrative guide introduces inventory reservation after the buyer and
order service are familiar. `C` identifies components. A circled number
identifies an overview relationship or exchange. The diagrams use the same
names and ID meanings. Gray is familiar context; blue is what this view newly explains.
The tints are enhanced Mermaid syntax and need verification in the target host
and both themes. The labels and prose carry the mapping without color.

## Architecture overview

The arrows here show direct request relationships, not an execution schedule.
`②` is the connection whose runtime behavior is expanded below.

```mermaid
---
config:
  look: classic
---
flowchart LR
    subgraph Device[Buyer device]
        Buyer[C1 Buyer]
    end
    subgraph Application[Application services]
        Orders[C2 Order service]
        Stock[C3 Inventory service]
    end
    Buyer -->|① Submit order| Orders
    Orders -->|② Reserve stock| Stock
    style Device fill:#8080801a
    style Application fill:#8080801a
    style Stock stroke:#3b82f6,stroke-width:3px
```

## Runtime overview

The messages run top to bottom. The `②` request and result form one exchange;
its implementation details are intentionally omitted here. The result must
return before this example's `③` message. These arrows state that order for
this illustrative path only.

```mermaid
---
config:
  look: classic
---
sequenceDiagram
    box rgba(128,128,128,0.10) Buyer device
        participant Buyer as C1 Buyer
    end
    box rgba(128,128,128,0.10) Application services
        participant Orders as C2 Order service
    end
    box rgba(59,130,246,0.12) Newly explained service
        participant Stock as C3 Inventory service
    end
    Buyer->>Orders: ① Submit order
    rect rgba(59,130,246,0.12)
        Orders->>Stock: ② Reserve stock
        Stock-->>Orders: ② Reservation result
    end
    Orders-->>Buyer: ③ Report outcome
```

## ② Reserve stock close-up

Expands [② in the runtime overview](#runtime-overview). Entry: the order
service requests reservation. Input: order and quantity. Outcome: a stored
reservation or a failure result returned to the order service. Continuation:
the order service reports an outcome to the buyer. The store is newly visible
internal detail of the inventory service; `C1` is omitted and its ID is not
reused. The happy path below does not assert that all failures are shown.

```mermaid
---
config:
  look: classic
---
sequenceDiagram
    box rgba(128,128,128,0.10) Application services
        participant Orders as C2 Order service
        participant Stock as C3 Inventory service
    end
    box rgba(59,130,246,0.12) Newly explained storage
        participant Store as C4 Stock store
    end
    rect rgba(59,130,246,0.12)
        Orders->>Stock: ② 1 Request reservation
        Stock->>Store: 2 Check quantity
        Store-->>Stock: 3 Return quantity
        Stock->>Store: 4 Save reservation
        Store-->>Stock: 5 Confirm saved
        Stock-->>Orders: 6 Return result
    end
```

Local numbers `1` through `6` describe ordering inside this close-up. They do
not replace `②`, and they have no meaning in the other diagrams. Exact storage
operations, consistency guarantees, and failure handling would be established
from source evidence in a diagram of a real system.
