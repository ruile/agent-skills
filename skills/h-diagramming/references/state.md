# State views

Use Mermaid `stateDiagram-v2` when the reader asks what status an entity can
occupy and what causes it to change. Draw states as conditions that persist,
not as actions. Put the triggering event or guard on a transition; describe
long conditions beside the diagram. Show the initial and final states with
Mermaid `[*]` when they are meaningful. The brackets here are required source
syntax, not visible-label punctuation.

Keep the same entity and state names across related views. A close-up may
expand a composite state or an important transition, but use a circled number
only when it traces back to a numbered overview relationship. Do not number
every state merely because another view uses numbered components. Show failure
and recovery transitions when they affect the question.

Composite states, concurrency, and styling are outside Codex's documented
terminal subset. If the target cannot show them, keep the Mermaid source and
explain the boundary and ordering in prose. Check light and dark rendering
before applying the shared tints of either color mode. See [portability](portability.md)
and [official state syntax](https://mermaid.js.org/syntax/stateDiagram.html).
