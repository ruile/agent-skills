# Web UI foundations

## Hierarchy and controls

- Give the current task the most space and prominence. Put its primary action
  next to the content it acts on. Keep history, preferences, and other secondary
  controls quiet and contextual. Use helper text where it changes what someone
  can do or understand.
- Use a consistent filled selection with an accessible selected or pressed state.
  Give keyboard focus its own visible treatment. Keep labels and domain content
  visually distinct from controls, including on diagrams and canvases.
- Reuse native controls and the product's shared primitives. Keep domain data
  and decisions in their owning layer. Pass display data and events to controls.
  Retire equivalent custom behavior after its callers use the shared control and
  its keyboard, focus, and state behavior has been checked.

## Tokens and appearance

- Define semantic roles for text, muted text, surface, raised surface, borders,
  action, focus, and selection. Pair filled backgrounds with their intended text
  colors. Use distinct type roles for headings and controls, a small spacing and
  radius scale, and restrained transitions driven by duration and easing tokens.
- Keep token names stable across palettes. Connect product roles to the values in
  the product's theme layer. The starter CSS owns example defaults. Each product's
  theme and component code owns its production values and behavior.
- When time-of-day appearance fits the product, resolve automatic appearance
  from local time and refresh it at boundaries and when the page becomes visible.
  Keep manual selection in effect until the person chooses Automatic. Preserve it
  across reloads when storage is available. Keep the current session usable when
  storage fails.
## Motion

- Define shared tokens for control feedback, surface entry, surface exit, and
  easing. A useful starting point is 220 ms for controls, 280 ms for entry,
  220 ms for exit, and `cubic-bezier(.22, 1, .36, 1)`. Tune them in the product
  at normal interaction speed; avoid isolated, overly quick transitions.
- Apply motion consistently through shared controls: tabs, menus, dialogs,
  disclosures, selection, and appearance changes. Check both opening and
  closing. Keep exiting surfaces mounted until their exit completes, with a
  fallback completion path and correct focus restoration.
- Use motion for feedback and orientation. Keep text and reading geometry
  stable during theme and selection changes. Animate specific properties;
  avoid broad transitions that interfere with dragging or scrolling.
- Respect reduced motion. Preserve immediate state changes, keyboard operation,
  and visible focus without requiring an animation to complete.

## Browser verification

- Open the actual affected UI at ordinary narrow and wide sizes. Check the opening
  context and primary action, long labels, text and control contrast, visible
  focus, keyboard operation, and any relevant loading or error states.
- Exercise the paths the change touches. Select and clear a choice, open and close
  details, navigate and return, expand and collapse, or scroll as relevant. Check
  that focus, selection, and viewport return as the agreed behavior requires.
- For drag or other motion, observe what happens between start and finish. For a
  reading task, follow the intended path at normal size. Endpoint assertions and
  geometry checks cover their specific properties. Browser observation covers
  behavior during interaction and the legibility of the rendered result.
- Exercise supported themes, automatic and manual selection, and reduced motion.
  Report which paths, viewport sizes, and appearance states were observed.


## Interaction and recovery checks

- Walk each action in both directions with the mouse and keyboard. Restore
  the exact source, selection, scroll, focus and unfinished work on return.
  Offer a way to undo automatic decisions and explain the evidence for them.
- Start with a quiet, legible reading surface. Use typography and spacing for
  hierarchy. Add decoration only when it serves this product. Prefer a clear
  icon with an accessible name and shortcut hint for familiar actions. Avoid
  emoji controls, decorative badges, persistent instructions and repeated labels.
- Let choices emerge in context. Remember explicit choices locally. Reveal
  diagnostics on demand. Keep actions stationary through long titles, streaming,
  failures and language changes. Allow the variable content to wrap or truncate
  with the full value accessible. Test at the smallest supported window.
- Exercise empty, loading, partial, stale, offline, interrupted and recovered
  states separately. Name the affected content and last successful check.
  Keep unaffected work available, including drafting during long tasks.
  Reserve global interruptions for genuine risk of losing work.
- Restore drafts after restart and make queued requests editable and removable.
  Distinguish waiting from acknowledged delivery. Retry safe reads after wake
  or reconnection. When a write may already have succeeded, reconcile before
  offering another attempt. Verify the transition back to normal without a jump.
