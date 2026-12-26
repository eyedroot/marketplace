# eyedroot marketplace

[한국어](README.ko.md) · [Software guide](plugins/software/README.md) · [Installation](#installation)

Reusable skills for Claude Code and Codex. Start with **software:app-defaults** when building a desktop or mobile app. It covers the everyday details that rarely make it into the first prompt, including Cmd+P file search, Light, Dark and System appearance options, and draft recovery after an update.

[![Desktop and mobile app defaults, including shortcuts, file moves, draft recovery and localization](plugins/software/assets/app-defaults.png)](plugins/software/README.md)

[Download the graphic for X](plugins/software/assets/app-defaults.png) · [Editable SVG](plugins/software/assets/app-defaults.svg) · [Post draft](plugins/software/README.md#x-post)

## Plugins

| Plugin | Skills or command | Use it for |
| --- | --- | --- |
| [software](plugins/software/README.md) | app-defaults | [Desktop](plugins/software/skills/app-defaults/references/desktop.md) and [mobile](plugins/software/skills/app-defaults/references/mobile.md) behavior, settings, localization and updates |
| [design](plugins/design/README.md) | design-init, design-system, design-review | Product rules, UI implementation and visual verification |
| [bullet-style](plugins/bullet-style/README.md) | bullet-notes | Korean notes with nested bullets, on explicit request |
| [wiki-brief](plugins/wiki-brief/README.md) | wiki-brief | Reader-focused wiki summaries, on explicit request |
| [note-writing](plugins/note-writing/README.md) | note-writing | Quiet and Obsidian notes with portable diagrams |
| [with-codex](plugins/with-codex/README.md) | /with-codex:with-codex | Claude Code command for a second opinion from Codex |

## Installation

### Claude Code marketplace

After publication, install the desired plugin from GitHub. Replace software with another plugin name as needed.

```text
/plugin marketplace add eyedroot/marketplace
/plugin install software@eyedroot
```

In a new session, try `/software:app-defaults Build a Markdown editor for macOS.`

### Local installation

From the checkout root, link the skill for Codex and Claude Code. Keep just the desired host if you already installed the plugin elsewhere. Existing paths are preserved.

```bash
for base in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$base"
  target="$base/app-defaults"
  if [ ! -e "$target" ] && [ ! -L "$target" ]; then
    ln -s "$PWD/plugins/software/skills/app-defaults" "$target"
  fi
done
```

Start a new session. Use the name shown in the skill picker. For this checkout the names are `$software:app-defaults` in Codex or `/app-defaults` in Claude Code. For other skills, use their folder under `plugins/<plugin>/skills/`. See [design setup](plugins/design/README.md) for the optional web checks.

Automatic selection depends on the host and request. For consistent use, add this instruction to the project's AGENTS.md or CLAUDE.md.

> Read app-defaults when starting or reviewing a desktop or mobile product. For feature changes, apply only the relevant platform guidance within the requested scope.

For project-only use, link the skill under the target project’s `.agents/skills/` instead. For local Claude Code marketplace testing, use `/plugin marketplace add /absolute/path/to/marketplace` instead of linking the same skill twice.

## Repository layout

The [catalog](.claude-plugin/marketplace.json) points to each plugin's `.claude-plugin/plugin.json`. Shared skills use `skills/<name>/SKILL.md`. Codex-specific invocation policies live in `agents/openai.yaml` when needed. Claude Code commands live in `commands/`.

[Claude Code plugins](https://code.claude.com/docs/en/plugin-marketplaces) · [Codex skills](https://developers.openai.com/codex/skills/) · [MIT license](LICENSE)
