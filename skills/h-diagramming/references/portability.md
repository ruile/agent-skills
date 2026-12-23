# Mermaid portability

Mermaid syntax is contextual: a character can be structural in one grammar and
ordinary text in another. There is no universal punctuation blacklist. The
shared skill's ASCII visible-label rule is a conservative default, not proof
that a diagram will parse or render. Keep Mermaid syntax characters in source
where required; do not replace operators with typographic arrows.

| Context | Documented hazard | Portable default |
| --- | --- | --- |
| Flowchart or sequence | Lowercase `end` can be read as a terminator | Use `End` or a descriptive phrase in labels |
| Flowchart shape label | Unquoted parentheses or brackets can be parsed as shape syntax | Use plain labels; quote a needed exception and test it |
| Flowchart edge label | `|` delimits a pipe-style label | Keep raw pipes out of visible edge text |
| Flowchart edge to an ID starting `o` or `x` | `A---oB` or `A---xB` changes the edge style | Add a space or capitalize the ID |
| Sequence message | A raw semicolon can separate statements | Omit it from visible text; put exact code in prose |
| Sequence arrow | Arrow spellings have distinct meanings and some require newer Mermaid | Prefer documented `->>` and `-->>` for ordinary calls and responses |
| Sequence `box` color | Hex `#...` is interpreted as comment syntax | Use documented `rgb(...)` or `rgba(...)` in `box` and `rect` |
| Comments | `%%{` can resemble a directive | Keep comment syntax simple |

Mermaid documents `#59;` to escape a semicolon in a sequence message, but
Codex's documented terminal subset does not support entity escapes. Quoting or
escaping can make punctuation valid in Mermaid without making it portable to
every host. Brackets are not universally unsafe: Mermaid's sequence syntax
even permits enclosing `end` in brackets. Ordinary Unicode text is supported
by Mermaid and by Codex's terminal subset; the ASCII default protects the
shared examples from uneven host parsing and typography, not from a universal
Unicode defect. See [Mermaid's syntax reference](https://mermaid.js.org/intro/syntax-reference.html),
[flowchart syntax](https://mermaid.js.org/syntax/flowchart.html), and
[sequence syntax](https://mermaid.js.org/syntax/sequenceDiagram.html).

## Host differences

- [GitHub](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
  renders Mermaid fenced blocks and provides an `info` diagram to check the
  Mermaid version currently deployed. Do not assume that version is fixed.
- [VS Code](https://code.visualstudio.com/docs/languages/markdown) has built-in
  Mermaid Markdown preview in current releases; older versions and extensions
  can differ.
- Cursor has several preview surfaces. Its [release notes](https://prod.cursor.com/docs/release-notes)
  describe Mermaid in Markdown preview, while a [Cursor staff explanation](https://forum.cursor.com/t/improve-markdown-preview-mermaid-rendering/172321/5)
  reports a narrower set of diagram types in Cursor's own preview than in the
  classic preview with an extension. Check the actual surface.
- OpenAI's [Codex terminal renderer](https://github.com/openai/codex/blob/main/codex-rs/mermaid/README.md)
  implements a bounded Mermaid subset. Its documentation excludes flowchart
  subgraphs, sequence boxes and rectangles, styling, frontmatter, directives,
  and escapes. That is not a compatibility specification for Codex desktop.

Mermaid 12 defaults several types to the categorical `redux-color` theme and
`neo` look. Where supported, diagram [frontmatter](https://mermaid.js.org/config/configuration.html)
with only `look: classic` reduces decorative borders without fixing a light or
dark palette. It requires Mermaid 10.5.0 or later and is absent from Codex's
documented terminal subset. Do not mistake a host's default colors for colors
explicitly specified by the diagram. See [Mermaid theming](https://mermaid.js.org/config/theming.html).

## Verification

For a reusable diagram pattern, check Mermaid syntax, then render the exact
Markdown in each intended host and inspect both themes where applicable.
Record the host surface and version, whether it parsed, whether relationships
and labels remained legible, and whether color retained its meaning. A local
Mermaid parser or CLI verifies only its own version. If a host cannot show the
enhanced styling, preserve the labels and Mermaid source and explain the
relationship beside it. Never infer the cause of a rendering error from a
single failed example.
