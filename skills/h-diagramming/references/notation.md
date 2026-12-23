# Shared notation and visual grammar

Use these conventions across related Mermaid views. The IDs and circled numbers
that link views are in [linked views](linked-views.md).

## Space and proximity

Put labels next to the nodes, arrows, or groups they describe. Group by a real
boundary, not by visual symmetry. Leave enough separation that unrelated groups
do not look connected. Prefer a second linked diagram to a large view with
crossings, tiny labels, or distant explanations. Mermaid controls layout, so
inspect the rendered result and revise scope or direction when proximity is
misleading. A link crossing a boundary should make its endpoints clear; do not
infer a network hop from column position.

## Color semantics

Each diagram uses one of two modes. Explain mode teaches how something works.
Change mode shows a change, such as a pull request or proposal, in one
superimposed picture: the result with the removed parts still drawn. Never
mix the explain-mode blue with change-mode colors in one diagram; a set of
views may use different modes per diagram. Gray means already there in both.

### Shared

| Meaning | Treatment |
| --- | --- |
| Familiar context or boundary in a sequence or group | `rgba(128,128,128,0.10)` fill; `#8080801a` for a flowchart group |

### Explain mode

| Meaning | Treatment |
| --- | --- |
| Newly explained sequence component or flow | `rgba(59,130,246,0.12)` fill |
| Newly explained flowchart node | `stroke:#3b82f6,stroke-width:3px` with host-controlled fill and text |

### Change mode

These are GitHub's diff colors, so a reviewer already knows them.

| Meaning | Flowchart node | Arrow | Sequence `rect` |
| --- | --- | --- | --- |
| Unchanged | `fill:#eaeef2,stroke:#6e7781,color:#24292f` | Default | None |
| Added | `fill:#dafbe1,stroke:#1a7f37,color:#1f2328` | `stroke:#1a7f37,stroke-width:2px` | `rgba(26,127,55,0.25)` |
| Removed | `fill:#ffebe9,stroke:#d1242f,color:#1f2328,stroke-dasharray:5 4` | `stroke:#d1242f,stroke-width:2px,stroke-dasharray:5 4` | `rgba(209,36,47,0.18)` |
| Changed | `fill:#fff8c5,stroke:#9a6700,color:#1f2328` | `stroke:#9a6700,stroke-width:2px` | `rgba(255,191,0,0.18)` |

Define the node treatments once as `classDef` lines and attach them with
`:::name`; color arrows with `linkStyle`, counting edges from 0 in declaration
order. Change-mode nodes set fill and text together, so text stays readable in
both themes. Dashes mark removed nodes and arrows, so removal does not depend on
color; label a removed arrow `removed` and say in prose what was added, removed,
or changed. Change mode needs no legend. A slice repeats its overview number in
its heading and keeps the same colors for the parts it expands.

### Explain mode emphasis

Blue means newly **explained in this view**, not new in the software. It may
highlight a component being introduced or an interaction among familiar
components. If a familiar component is opened to explain new internals, color
the newly explained part rather than recoloring every familiar part. A general
overview with no focal lesson needs no blue. Avoid assigning distinct hues to
component types; use labels and boundaries for those distinctions.

Mermaid 12 defaults several diagram types to a categorical theme and `neo`
look. Where supported, request only `look: classic` in diagram frontmatter so
the host still selects its light or dark theme. Do not fix `theme: neutral`,
`theme: redux`, or another light-only theme in a diagram meant for both modes.
The small source pattern is:

```text
---
config:
  look: classic
---
```

Place it at the top of the Mermaid source, before `flowchart` or
`sequenceDiagram`. It is source configuration, not a visible diagram label.
Omit it when a target renderer cannot parse frontmatter. Change-mode diagrams
may omit it. This controls the look, not every host's palette or typography.

These values are shared design tokens, not a guarantee of identical appearance
across Mermaid versions, hosts, or light and dark themes. Sequence `box` and
`rect` accept `rgba(...)`. In explain-mode flowcharts, prefer a blue node
border to a blue node fill: a host may retain white node text when a
translucent fill becomes pale in light mode. Leave explain-mode node fill and
text to the host theme. Use a tinted group backdrop only after checking its
labels and connections. Do not assume one color expression works in every
diagram grammar. Keep text and arrows theme-controlled where the mode allows,
and never make color the sole source of meaning. Include a short text legend
in a progressive explain-mode series. Inspect both light and dark results;
alpha fills may be too subtle in one theme.

The semantic mapping should stay fixed even when a diagram type or renderer
cannot show the tint. The repeated number or ID, wording, and heading then
carry the cross-view link.
