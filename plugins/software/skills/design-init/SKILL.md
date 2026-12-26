---
name: design-init
description: Initialize or revise a product's design guidelines, DESIGN.md, theme and first design tokens. Use design-system for individual screen changes.
---

# Product design guidelines

1. Identify the product root, audience, primary tasks, platforms, input methods, information density and languages. Read the existing DESIGN.md, theme, shared components and representative screens. Respect boundaries between apps in a monorepo.
2. Prefer the existing brand and platform conventions. Read only relevant references. Record the primary system and why it fits. Where scales differ, choose one value for each role.
   - [Apple HIG](references/apple-hig.md) for Apple apps and native controls
   - [Material 3](references/material-3.md) for Android and adaptive windows
   - [Fluent 2](references/fluent-2.md) for productivity sites and desktop tools
   - [Carbon](references/carbon.md) for tables and data-heavy interfaces
3. Use the [template](assets/DESIGN.md) to write DESIGN.md at the product root. Amend only relevant parts of an existing file. Replace examples with actual decisions and flag open issues. Stop here for documentation-only requests.
4. When implementation is in scope, define tokens in the existing theme, CSS variables or native styles and connect representative components. Keep one source of truth and document paths and usage. Do not install a framework while the stack is undecided.
5. If the UI runs, use design-review on representative screens. Leave initial baseline approval to the user. Report changed files and untested environments separately.
