# Entity relationship views

Use Mermaid `erDiagram` when the question is about stored entities, their
relationships, or cardinality. Show relevant entities and the minimum and
maximum participation on each end. Label a relationship with a short verb that
describes it; put business rules that exceed the diagram's notation beside it.
Show key attributes only when they help explain identity or a data contract.

An ER relationship is a data-model fact, not a chronological request. Do not
apply process-stage numbers to its edges. Reuse a `C` ID or circled number
only when the surrounding guide explicitly maps an entity or relationship to another
view; explain that mapping because software components and data entities are
different kinds of things. If several relationships cross, narrow the view or
split it into linked subsets rather than shrinking the labels.

Mermaid ER cardinality symbols, braces, and attribute blocks are required
source grammar and are exempt from the visible-label rule. Keep displayed
entity and relationship text short and ASCII by default. Check the intended
host before using newer ER features or styling. See [portability](portability.md)
and [official ER syntax](https://mermaid.js.org/syntax/entityRelationshipDiagram.html).
