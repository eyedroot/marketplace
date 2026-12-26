---
name: design-system
description: Build or change web, iOS, Android and macOS screens and UI components using existing design tokens. Covers layout, typography, tracking, spacing, alignment, themes and responsive behavior. Skip backend and review-only work.
---

# Screen implementation

1. Read the nearest DESIGN.md, linked theme, shared components and similar screens for the target app. Identify affected states. Follow existing conventions if the document is absent. Use design-init only when establishing product rules.
2. Map each element to a token by role. Card padding and the gap between cards can have the same value but different purposes. Check for parent gaps combined with child margins. Resolve design and code differences within scope using explicit requirements and product rules.
3. After fonts load, inspect Korean, English, numbers and long titles. Check available width, wrapping, minimum widths and fixed heights before tightening letter spacing. Preserve system text scaling and safe areas.
4. Choose new values from the existing scale. Check other consumers before changing shared tokens. Update DESIGN.md only when product rules change.
5. Use design-review after UI changes. If unavailable, render the affected states directly and check alignment, overflow and keyboard focus at normal and narrow widths. Separate observations from remaining limitations.
