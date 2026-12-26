# software

[한국어](README.ko.md) · [Master skill](skills/app-defaults/SKILL.md) · [Desktop](skills/app-defaults/references/desktop.md) · [Mobile](skills/app-defaults/references/mobile.md)

Ask for a Markdown editor and the agent should already know how you expect to find a file, move it and recover a draft after an update. **software:app-defaults** gives Claude Code and Codex those decisions up front.

![Desktop keyboard shortcuts and file controls compared with mobile navigation, recovery and updates](assets/app-defaults.png)

[PNG for X, 1600 × 900](assets/app-defaults.png) · [Editable SVG](assets/app-defaults.svg)

## Installation

In Claude Code, install the published plugin and start a new session.

```text
/plugin install software --marketplace eyedroot/marketplace
/software:app-defaults Build a macOS Markdown workspace in Swift.
```

For Codex or a local checkout, use the [local installation](../../README.md#local-installation) and start a new session. Try `$software:app-defaults Review the Expo app’s update flow without editing files.`

## Platform decisions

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

The skill reads the applicable guide for Swift, Tauri 2 with Rust, Rust with Rune, or Expo and React Native. It works alongside [design](../design/README.md) for visual decisions. A narrow fix stays narrow. A review leaves files untouched. Publishing remains a separate decision.

## X post

> I made one skill for the app basics I kept repeating to Claude Code and Codex. Quick Open and movable sidebars on desktop. Draft recovery on mobile. Multiple languages, Light / Dark / System, and update prompts on both.
>
> https://github.com/eyedroot/marketplace
