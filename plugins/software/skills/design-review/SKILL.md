---
name: design-review
description: Render and review web or native screens for visual regressions, responsive layout, screenshot differences, tracking, spacing, alignment and overflow after UI changes or on request. Skip general code review.
---

# Visual verification

1. Read the product DESIGN.md, actual tokens and affected screens. Leave source and baselines untouched in review-only mode. Honor static-only scope. Use test accounts and synthetic data. Keep private captures local.
2. Match data, locale, fonts, theme and scale. On the web, check phone, tablet and desktop widths and both sides of affected breakpoints. Prefer existing tests and use the [web checks](web.md) as needed. For native apps, check window size, safe areas, scaled text and the keyboard in a simulator or test app.
3. Open captures and inspect heading hierarchy, shared edges, group spacing, Korean wrapping, icon placement, overlap and clipping. Check long strings, empty lists, errors, focus and dark mode where relevant. Distinguish a scrollable table from page overflow.
4. For deviations record the element, expected and actual values and viewport. Inspect changed regions before judging a baseline difference. When authorized, fix the cause and repeat under identical conditions. If the same issue persists twice, test the assumption and report the remaining cause. Never refresh a baseline just to pass.
5. Report screens, sizes, results, evidence paths and outstanding checks. If rendering is unavailable, state the limits of static inspection.
