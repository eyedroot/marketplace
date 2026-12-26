# eyedroot marketplace

[한국어](README.ko.md) · [Software guide](plugins/software/README.md) · [Installation](#installation)

Skills for Claude Code and Codex. Install **software** once for desktop and mobile defaults, design guidelines, UI implementation and visual review. Use the four skills together for a new app or pick one for a specific change.

[![Four software skills for app defaults, design guidelines, screen implementation and visual checks](plugins/software/assets/software.png)](plugins/software/README.md)

[Download the graphic for X](plugins/software/assets/software.png) · [Editable SVG](plugins/software/assets/software.svg) · [Post draft](plugins/software/README.md#x-post)

## Plugins

| Plugin | Skills or command | Use it for |
| --- | --- | --- |
| [software](plugins/software/README.md) | app-defaults, design-init, design-system, design-review | App behavior, design guidelines, UI implementation and visual checks |
| [bullet-style](plugins/bullet-style/README.md) | bullet-notes | Korean notes with nested bullets, on explicit request |
| [wiki-brief](plugins/wiki-brief/README.md) | wiki-brief | Reader-focused wiki summaries, on explicit request |
| [note-writing](plugins/note-writing/README.md) | note-writing | Quiet and Obsidian notes with portable diagrams |
| [with-codex](plugins/with-codex/README.md) | /with-codex:with-codex | Claude Code command for a second opinion from Codex |

## Installation

### Claude Code marketplace

Install the desired plugin from GitHub. Replace software with another plugin name as needed.

```text
/plugin marketplace add eyedroot/marketplace
/plugin install software@eyedroot
```

In a new session, try `/software:app-defaults Build a Markdown editor for macOS.`

### Local installation

Run this from the checkout root to link all four skills for Codex and Claude Code. Choose either local links or a marketplace install for the same host.

```bash
bash plugins/software/link-skills.sh
```

The script migrates old design links pointing into this checkout. It stops before making changes if another file or link occupies a skill path. Start a new session. Try `$software:design-review` in Codex or `/design-review` with Claude Code local links. See [migration and web checks](plugins/software/README.md#migration).

For project-only use, link individual skill folders under the target project’s `.agents/skills/`. For local Claude Code marketplace testing, use `/plugin marketplace add /absolute/path/to/marketplace`.

## Repository layout

The [catalog](.claude-plugin/marketplace.json) points to each plugin's `.claude-plugin/plugin.json`. Shared skills use `skills/<name>/SKILL.md`. Codex-specific invocation policies live in `agents/openai.yaml` when needed. Claude Code commands live in `commands/`.

[Claude Code plugins](https://code.claude.com/docs/en/plugin-marketplaces) · [Codex skills](https://developers.openai.com/codex/skills/) · [MIT license](LICENSE)
