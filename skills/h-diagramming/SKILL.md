---
name: h-diagramming
description: Use Mermaid to explain code, systems, processes, designs, or changes, including every PR description.
license: MIT
---

# Diagramming

Make a system traceable at the reader's pace. Draw diagrams in Mermaid fenced
blocks. A focused question may need one diagram rather than a set.

<!-- core:start -->
## Draw

- Pick the view that answers the reader's question: a flowchart for parts,
  boundaries and paths, a sequence for interactions over time, a state diagram
  for status changes, a class or ER diagram for types and data. A small mapping
  may read better as a table.
- One idea per diagram, with a one-line purpose beside it. Aim for about 7
  nodes in an overview and split near 15; two linked diagrams read better than
  one crowded diagram.
- Lay out chains longer than about 5 steps top to bottom (`TD`). Use left to
  right (`LR`) only for short flows, because wide diagrams shrink or scroll.
- Group by a boundary that matters, such as ownership, where it runs, or
  access. Name parts after their owning repository, service or logical grouping
  when that helps.
- Say what arrows mean when it is not obvious: a call, data, a dependency, or a
  transition.
- When explaining real code, draw from the source, and keep current behavior
  separate from proposals.

## Labels

- Visible labels use only ASCII letters, digits and spaces, in a few words. Put
  paths, commands, code names and punctuation in the prose next to the diagram.
- No HTML, Markdown or line-break tags in labels.
- Use short IDs that start with a letter, and avoid Mermaid keywords such as
  `end`, `call`, `class` and `style` as IDs.

## Color

Start each diagram with this frontmatter, and do not force a theme, so the host
picks readable light and dark colors:

```text
---
config:
  look: classic
---
```

Leave familiar parts in the host's default colors and mark only what this
diagram newly explains in blue: a flowchart node with
`stroke:#3b82f6,stroke-width:3px`, or a sequence `rect` or `box` with
`rgba(59,130,246,0.12)`. A gray backdrop for a familiar group is `#8080801a` in
a flowchart or `rgba(128,128,128,0.10)` in a sequence. Use no other colors, and
say in the text what the blue marks.

## Check

Render every diagram before sending it and fix what fails. If it still fails,
simplify and retry. Say which renderer checked it, or that it is unchecked.
<!-- core:end -->

## More in this skill

- Type details: [flowchart](references/flowchart.md),
  [sequence](references/sequence.md), [state](references/state.md),
  [class](references/class.md), [ER](references/er.md). Read only the one you
  need, and [portability](references/portability.md) when a diagram must work
  in several hosts.
- An overview with close-ups: [linked views](references/linked-views.md) for
  the `C1` IDs and circled numbers `①` to `⑳` that tie views and prose
  together. Circled numbers are the one exception to the label rule.
- A change, such as a PR description:
  [change views](references/change-views.md) for change mode, which uses
  GitHub's diff colors and numbered slices. Never mix change colors with the
  explain blue in one diagram. Change-mode diagrams may omit the frontmatter.
- Exact color values and their limits per diagram type:
  [notation](references/notation.md).

The checker needs Python 3.10+, Node.js and a browser supported by Mermaid CLI.
It uses npx to fetch and run Mermaid CLI if missing. Follow the environment's
permissions for package installation and execution. If unavailable, report
the diagram as unchecked.

Run `python3 scripts/check-diagrams.py` from this skill directory
on the Markdown, as a file argument or on
standard input, and fix every reported issue. It checks frontmatter, label
characters, colors and color modes, then renders each diagram with mermaid-cli
through `npx` and reports parse errors and labels missing from the output. Exit
status 3 means `npx`, the npm registry or the renderer's browser is
unavailable, so the diagram is unchecked; the other checks still run. It does not check meaning: at normal size, check that a reader can
trace the path, and inspect light and dark themes when color is used.

Use public labels or placeholders for secrets. Creating a diagram does not
authorize publishing it or changing the depicted system.
