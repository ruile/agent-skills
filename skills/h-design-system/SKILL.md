---
name: h-design-system
description: Use when asked to design or revise a web UI's shared visual foundations, reusable controls, or theme behavior, or when explicitly invoked.
license: MIT
---

# Interface design systems

1. Inspect the product's existing tokens, shared controls, and affected flows.
   Start from the task the person is trying to complete. Use the product's
   production code as the authority for its visual and interaction behavior.
2. Read [foundations](references/foundations.md) for the roles and checks that
   apply. Reuse accessible controls and semantic tokens before adding variants.
   Follow the product’s locale and time format. Include the date when the day would otherwise be ambiguous.
   Use [starter tokens](examples/tokens.css) when a prototype needs defaults.
3. Design for symmetry. Make the return path as predictable as the way in.
   Preserve context through back, forward, cancel, undo and retry. Keep controls
   in place while labels, content and activity change. Keep the default visual
   treatment neutral and let each product choose its own character.
4. Design recovery alongside success. Show the scope of a failure, preserve
   usable content and edits, and distinguish missing, stale and empty data.
5. Exercise the affected user paths in the browser at ordinary viewing sizes.
   Check shared motion in both directions and with reduced motion. Match the
   check to the claim and report the states and interactions observed.

Open the [standalone specimen](examples/index.html) for a small example of
content hierarchy, filled selection, keyboard focus, and automatic and manual
appearance. Run it with a local static server rooted in `examples`.
