---
name: app-defaults
description: Use when starting, building, or auditing a desktop or mobile app, even if the user only describes its core feature. Cover localization, Light, Dark and System appearance, desktop file commands and sidebars, mobile navigation and lifecycle, settings, and updates. Includes Swift, Tauri 2, Rust with Rune, Expo and React Native. Skip standalone web sites, backend work and purely visual edits.
---

# App defaults

1. Identify the product root, platforms, distribution channels, primary user task and existing conventions from manifests, project instructions and nearby code. Honor explicit choices and preserve existing user preferences. A framework alone does not determine the platform.
2. Read the applicable guide. For a shared product, apply both to their respective targets.
   - [Desktop](references/desktop.md) for installed computer apps.
   - [Mobile](references/mobile.md) for phone and tablet apps.
3. In a new app, include applicable defaults in the implementation and tests without waiting for a feature-by-feature request. For a scoped change, follow only the affected paths. For planning or review, leave files untouched and identify gaps with evidence. Skip capabilities without a corresponding product concept, such as file moves in a timer. Never introduce accounts, analytics or a release service just to fill a checklist.
4. Reuse the product's settings, command, storage and update mechanisms. When available, use design-init for initial visual rules, design-system for UI changes and design-review for rendered checks. Otherwise follow the existing theme and inspect the rendered result directly.
5. Exercise actual entry points with synthetic data and isolated settings. Report what changed, checks run, runtime observations and unverified paths separately. Identify any skipped default that a user might expect and why. Do not sign, publish, send notifications or change live services without authorization.

## Shared behavior

- Start with English as the source, initial language and missing-key fallback for new products. Ship a second complete locale from the first screen. Use the requested languages or English and Korean when unspecified. Respect an existing system-first policy. Offer System and explicit languages in Settings, persist stable codes, and resolve unsupported locales to English. Preserve the preference through restart and upgrade.
- Localize complete messages, plural forms, menus, errors, permission explanations and accessibility labels. Keep stored identifiers, paths and user content unchanged. Format dates and numbers for the selected locale. Check key and placeholder parity, live switching, a missing translation, long strings and composed text input.
- Offer **Light**, **Dark** and **System** under Settings → Appearance on both desktop and mobile. Default new installations to System. Persist the choice (light, dark or system) separately from the effective colors. Apply changes immediately across open views. Only System follows OS appearance changes, including on resume. Switching back to System uses the current OS theme.
- Verify all three choices. Toggle the OS between light and dark in each mode, relaunch and verify both the selected option and the rendered colors. Check contrast, icons, focus, selection and dialogs. Preserve user overrides through upgrades.
- Give the primary action a discoverable route. Provide accessible names, predictable focus and alternatives to gestures. Respect scaled text. Show progress, a useful empty state and recovery from failure. Prevent duplicate effects on repeated input.
- Preserve drafts and settings across interruption. Detect conflicting writes, offer recovery and avoid silent overwrites. Test interrupted saves, offline retry and relaunch using representative data.
- Separate checking for a release from applying it. Explain the version or change, offer an explicit choice before an app-controlled install or reload, and keep work usable after deferral or failure. Follow the distribution channel's rules. Never claim an update works based only on a build, feed or mock.
