# bullet-style

[한국어](README.ko.md) · [Marketplace](../../README.md)

Use [bullet-notes](skills/bullet-notes/SKILL.md) to turn working material into a **Korean note for later use**. The instructions are in English. The note uses short Korean endings and nested bullets.

## Example request

> $bullet-style:bullet-notes Turn these troubleshooting notes into an Obsidian entry. Keep the failed attempts and the reason we chose the fix.

The note opens with the cause or conclusion. Supporting observations sit beneath it. Commands keep their original syntax, and the note ends after the last useful detail. See the [Korean example](README.ko.md#출력-예시) for the resulting style.

## Installation and invocation

Install the plugin in Claude Code.

```text
/plugin install bullet-style --marketplace eyedroot/marketplace
```

Use it for meeting minutes, work logs, reports, troubleshooting records, or technical notes destined for Obsidian, Notion, or Confluence. For a short guide another team will act on, use [wiki-brief](../wiki-brief/README.md).

Invoke the skill explicitly. In Codex, use `$bullet-style:bullet-notes`. With the Claude Code plugin, use `/bullet-style:bullet-notes`. Both read the same skill file. The [Codex policy](skills/bullet-notes/agents/openai.yaml) disables implicit invocation. Chat, code explanations, recommendations, and progress updates keep their usual style.
