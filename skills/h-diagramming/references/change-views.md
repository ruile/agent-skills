# A change overview and a ② slice

## Rules

To show a change, draw one change-mode overview of the result with the removed
parts still on it, like a diff, so before and after read as one picture. Number
the changes that need explanation, then add a slice for each consequential one:
any diagram type, headed with the same number, in the same change colors. A
small change needs only the overview. The color values are in
[notation](notation.md).

Flowchart nodes use these classes, and arrows use the same stroke values in
`linkStyle`:

```text
classDef ctx fill:#eaeef2,stroke:#6e7781,color:#24292f
classDef add fill:#dafbe1,stroke:#1a7f37,color:#1f2328
classDef del fill:#ffebe9,stroke:#d1242f,color:#1f2328,stroke-dasharray:5 4
classDef mod fill:#fff8c5,stroke:#9a6700,color:#1f2328
```

In sequence diagrams, wrap added, removed, and changed steps in `rect` with
`rgba(26,127,55,0.25)`, `rgba(209,36,47,0.18)`, or `rgba(255,191,0,0.18)`.

## Example

This illustrative change makes checkout reserve stock before charging the
buyer. Before it, the order service charged first and refunded the buyer when
stock had run out. Both diagrams use change mode: gray is unchanged, green is
added, amber is changed, and red dashed is removed. The labels and prose carry
the same meaning without color.

## Change overview

The overview shows the result with the removed part still drawn, so before and
after read as one picture. `①` and `②` match the bullets below; `②` is
expanded in a slice.

```mermaid
---
config:
  look: classic
---
flowchart LR
    Buyer[C1 Buyer]:::ctx
    Orders[C2 Order service]:::ctx
    Stock[C3 Inventory service]:::mod
    Pay[C4 Payment service]:::ctx
    Refund[Refund when stock ran out]:::del

    Buyer -->|Submit order| Orders
    Orders -->|① Reserve stock first| Stock
    Orders -->|② Charge after reservation| Pay
    Pay -.->|removed| Refund

    linkStyle 1 stroke:#1a7f37,stroke-width:2px
    linkStyle 2 stroke:#9a6700,stroke-width:2px
    linkStyle 3 stroke:#d1242f,stroke-width:2px,stroke-dasharray:5 4

    classDef ctx fill:#eaeef2,stroke:#6e7781,color:#24292f
    classDef del fill:#ffebe9,stroke:#d1242f,color:#1f2328,stroke-dasharray:5 4
    classDef mod fill:#fff8c5,stroke:#9a6700,color:#1f2328
```

- `①` The order service asks the inventory service to hold stock before
  anything else. The inventory service changes because it now keeps holds.
- `②` The charge moves after the hold, so a sold-out item is never charged
  and the refund path is removed.

## ② Charge after reservation

Expands `②` in the overview. Entry: the buyer has submitted an order. Outcome:
a charged order with stock held, or a rejected order with no charge. The
messages run top to bottom.

```mermaid
---
config:
  look: classic
---
sequenceDiagram
    participant Orders as C2 Order service
    participant Stock as C3 Inventory service
    participant Pay as C4 Payment service
    rect rgba(26,127,55,0.25)
        Orders->>Stock: ① Hold stock
        Stock-->>Orders: Stock held
    end
    rect rgba(255,191,0,0.18)
        Orders->>Pay: ② Charge buyer
        Pay-->>Orders: Charge result
    end
    rect rgba(209,36,47,0.18)
        Orders->>Pay: Refund when stock ran out
    end
```

The removed refund stretch is red and named in the prose, so the slice still
reads correctly without color. A slice can use any diagram type; it keeps the
overview's number in its heading and the same change colors.
