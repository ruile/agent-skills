# Sequence views

Use Mermaid `sequenceDiagram` when the order of interactions, responses, or
overlap answers the reader's question. Declare participants explicitly and
preserve their names, `C` labels, and relative order across related diagrams.
The line of messages runs from top to bottom; a participant's horizontal
position is a reading aid, not a network route.

An overview can label a meaningful exchange `② Reserve stock`. Its `②`
close-up can contain several local messages, including a result, while the
overview keeps only the detail needed to understand the larger flow. Put
`②` in the close-up heading and, when useful, its first message. Number
local messages manually only when it helps readers follow or refer to them;
local numbers are not stable cross-view IDs. Do not use numbering to imply a
total order for concurrent activity. Mermaid `autonumber` is available in
full Mermaid, but it is not a substitute for a stable circled number.

For ordinary calls and responses, use the documented `->>` solid arrowhead
and `-->>` dotted arrowhead. Explain whether the dotted line means a response
in this guide; Mermaid itself specifies the appearance, not the business
meaning. Use `loop`, `alt`, or a separate close-up when branches and retries
matter. Do not infer that a request's completion ends a participant's life.

Use `box` for participant zones and `rect` for a newly explained stretch, or in
change mode for an added, removed, or changed stretch, only when the intended
renderer supports them. Give zones meaningful names, keep
the result readable without tint, and use `rgba(...)` rather than a hex color
in sequence `box`. Codex's documented terminal renderer does not support
`box`, `rect`, or styling, so these remain enhanced source for that surface.
Avoid a colored `Note over` whose sole purpose is repeating a circled number;
the heading and entry message can carry that reference with less visual noise.

Keep message text free of raw semicolons; Mermaid uses them as statement
separators. Avoid lowercase `end` as a standalone label. Use documented arrow
operators rather than typographic arrows or version-specific variants unless
the target version has been verified. See [portability](portability.md), the
[linked example](linked-views.md), and [official sequence syntax](https://mermaid.js.org/syntax/sequenceDiagram.html).
