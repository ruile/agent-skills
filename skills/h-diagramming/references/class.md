# Class views

Use Mermaid `classDiagram` when the reader needs to understand types and their
relationships in code. Show the smallest set of classes that answers the
question. Choose the relationship operator for its actual meaning; do not
turn every connection into inheritance or aggregation. Include members only
when they explain responsibility or a relevant contract. Put long signatures
and exact code punctuation in adjacent prose under the shared label rule.

If a class corresponds to a component in another view, retain its `C` identity
in the title or adjacent explanation rather than pretending the component and
class are the same level of abstraction. A circled number belongs on a
relationship only when that specific relationship is expanded elsewhere. A class view is
structural; its placement and links do not define runtime order.

Class identifiers and labels have their own Mermaid grammar. Start with simple
letter-led identifiers and ASCII visible labels; check the target renderer
before using quoted labels, detailed member syntax, or styling. See
[portability](portability.md) and [official class syntax](https://mermaid.js.org/syntax/classDiagram.html).
