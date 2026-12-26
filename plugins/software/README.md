# software

[한국어](README.ko.md) · [Master skill](skills/app-defaults/SKILL.md) · [Desktop](skills/app-defaults/references/desktop.md) · [Mobile](skills/app-defaults/references/mobile.md)

**One plugin, four skills.** Ask for a Markdown editor and the agent can plan file search, apply your design tokens and check the rendered result. Use the design skills on web projects too. The app defaults target desktop and mobile products.

![Four software skills for app behavior, guidelines, UI implementation and visual review](assets/software.png)

[PNG for X, 1600 × 900](assets/software.png) · [Editable SVG](assets/software.svg)

## Skills

| Skill | Example request |
| --- | --- |
| [software:app-defaults](skills/app-defaults/SKILL.md) | Build a Mac editor with keyboard navigation, localization, appearance settings and updates. |
| [software:design-init](skills/design-init/SKILL.md) | Establish product guidelines and initial tokens using the [DESIGN.md template](skills/design-init/assets/DESIGN.md). |
| [software:design-system](skills/design-system/SKILL.md) | Apply the existing spacing and type scale to Settings. |
| [software:design-review](skills/design-review/SKILL.md) | Check narrow windows for clipped headings. Leave files untouched. |

## Installation

In Claude Code, install the published plugin and start a new session.

```text
/plugin install software --marketplace eyedroot/marketplace
/software:app-defaults Build a macOS Markdown workspace in Swift.
```

For Codex or a local checkout, use the [local installation](../../README.md#local-installation) and start a new session. Try `$software:app-defaults Review the Expo app’s update flow without editing files.`

## Migration

If you installed the former design plugin, refresh the Claude Code marketplace and install software or update your existing copy. After confirming all four skills in a new session, remove the older design plugin. Change the `design:` prefix in project instructions to `software:`.

For local links, update the checkout and rerun [local installation](../../README.md#local-installation). The script recognizes links to the former design paths even when their targets no longer exist.

For consistent selection, add this instruction to AGENTS.md or CLAUDE.md.

> Use app-defaults when building or reviewing desktop and mobile apps. Use design-init for initial design rules, design-system before UI changes and design-review after changes or for visual reviews. Respect read-only and static review scope.

## Web checks

With Node.js 20+ and Chrome installed, run these commands from the repository root. See [web checks](skills/design-review/web.md) for rule formats and screen-specific commands.

```bash
(cd plugins/software/skills/design-review && npm ci --ignore-scripts)
node plugins/software/tests/check-web.test.cjs
```

## Platform decisions

![Desktop keyboard shortcuts and file controls compared with mobile navigation, recovery and updates](assets/app-defaults.png)

[PNG for X, 1600 × 900](assets/app-defaults.png) · [Editable SVG](assets/app-defaults.svg)

| A user wants to… | Desktop | Mobile |
| --- | --- | --- |
| Find an item | Cmd+P opens file search. Escape returns focus. | Search is reachable by touch. Back restores the previous view. |
| Change a preference | Cmd+, reopens the same Settings window. The sidebar can switch sides. | Settings retains a language override across device locale changes. |
| Move an item | Right-click and drag use the same validation. A collision keeps the original safe. | A visible action opens a destination picker. Gestures remain optional. |
| Postpone an update | Later keeps the editor open. A manual check can reopen the offer. | Dismissal keeps the current session alive. Native changes use a new build. |

These are project defaults. Preserve existing assignments such as Print, and explain conflicts. A product without files does not need a file browser.

## Appearance

Settings offers **Light**, **Dark** and **System** on both platforms. New installs follow System. Change the OS theme while the app is open and again while it is in the background. Only System should follow those changes. Check that the selected option survives a restart and that new windows and sheets use the same colors.

## Scope and verification

Start new products in English with a second locale. For an existing product, keep the language policy and user choices. Verify the actual action, including failures such as a conflicting move, denied permission or offline restart. Report untested platforms and update paths.

The skill reads the applicable guide for Swift, Tauri 2 with Rust, Rust with Rune, or Expo and React Native. A narrow fix stays narrow. A review leaves files untouched. Publishing remains a separate decision.

## X post

> I put four skills in one software plugin for Claude Code and Codex. Set desktop and mobile defaults, define design tokens, build screens, then check the rendered UI for clipping and layout issues.
>
> https://github.com/eyedroot/marketplace
