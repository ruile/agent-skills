# Flowchart views

Use Mermaid `flowchart` for architecture, decisions, and data flow when those
questions are best answered by nodes and directed connections. Give one
diagram one primary arrow meaning. If a view mixes dependencies, requests,
and data transfer, label the difference in adjacent prose or split the view.

## Architecture

Choose `LR` when it lets the reader scan from caller to service to store; use
`TB` when that keeps boundaries and labels closer together. Use `subgraph` for
real ownership, execution, or trust zones when the target renderer supports it.
Place component `C` labels on nodes that recur across views. Label an important
connection `② Reserve stock` if a later view expands it. A connection's column
position does not imply that it passed through another component.

## Process and data flow

In a decision flow, put the condition in a decision node and label outgoing
branches with short answers. Keep the success path readable; show a relevant
failure or recovery path when it changes the outcome. In a data-flow view,
label what value moves and distinguish a data store from a transformation in
the accompanying text. Number ordered stages with circled numbers only when
another view or section refers back to them.

Keep connected labels near their arrows. Avoid forcing many crossings into one
diagram; choose another direction, reduce scope, or make a linked close-up.
Use the ASCII visible-label rule from the skill and the special cases in
[portability](portability.md). In particular, avoid lowercase `end` as a label,
and do not place an ID beginning with `o` or `x` immediately after `---`.

Mermaid supports quoted text for troublesome flowchart characters, but use it
only when the exact text is necessary and the target renderer has been checked.
For styling, use the [shared notation](notation.md). In explain mode, prefer a
blue border on a newly explained node while leaving its fill and text to the
host theme. A translucent blue node fill can make white theme-controlled text
unreadable in light mode. In change mode, attach the `ctx`, `add`, `del`, and
`mod` classes to nodes and color changed arrows with `linkStyle`; see the
[change example](change-views.md). Do not assume sequence `rgba(...)`
expressions work in flowchart `style` statements. The relationship should
remain clear without the accent.

See the [linked example](linked-views.md) and [official flowchart syntax](https://mermaid.js.org/syntax/flowchart.html).
