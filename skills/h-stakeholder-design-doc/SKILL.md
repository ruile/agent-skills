---
name: h-stakeholder-design-doc
description: Use when drafting a document that brings stakeholders from several teams onto the same page about a problem's current state, the issue, and proposed design options.
license: MIT
---

# Stakeholder design document

Write for readers from several teams who need to reach one decision. Keep it short, readable, and evidence-based; leave detail in the linked sources.

## Structure

1. Title: `<problem>: current state and design options`.
2. Status line stating that no decision has been made, with links to every related ticket.
3. Summary:
   - the problem in one or two sentences
   - the scope, such as which platforms or products are affected
   - what is actually needed, separated from what readers may assume
   - the options, marking the preferred one here only
   - the requirement, with each part marked fulfilled or not fulfilled today
4. Current state: a stage table with owner and effect, the source of the claims, a diagram, and the ownership boundary.
5. Issue: one sentence, a diagram, where the error appears, and the workaround.
6. One section per option, cleanest first, each with the same parts: what it is, diagram, minimal snippet, why it works, what changes, impact, and verification needed.
7. Comparison table with the same rows for every option.
8. Decisions needed, listing only what is still open.
9. References.

## Writing

- State known requirements as requirements and mark how far each is met. Reserve open questions for things nobody has answered.
- Name the scope explicitly. Use role names such as "platform provisioning" rather than a few team names that read as the full scope.
- Distinguish terms readers conflate, such as install, initialisation, and setup.
- Attribute current-state claims to the owning team and show their evidence, such as their instructions or a screenshot. Label claims inferred from code.
- Describe only what is true at publication. Write "verification is needed" rather than implying a test is already under way.
- Keep headings and labels neutral: no preference in option headings, and "Impact" rather than "Risks". Remove clauses that argue for an option.
- Quote external documentation directly when it backs an option.
- Draft from existing knowledge-base pages where they exist. Use small diagrams with labeled relationships. Check the current view against the source, distinguish proposals, and render locally as images when the publishing platform has no native renderer.
- Show the draft and obtain approval for the exact publishing target and title before any external write.
