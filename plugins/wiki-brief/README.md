# wiki-brief

[한국어](README.ko.md) · [Marketplace](../../README.md)

Use [wiki-brief](skills/wiki-brief/SKILL.md) to draft a short wiki or Confluence page for a specific audience. It writes in Korean by default and can follow a requested language. The skill and its [four outlines](skills/wiki-brief/references/examples.md) are in English.

## Example request

> $wiki-brief:wiki-brief Write an integration guide for the frontend team using the order preview response. Explain how to display a coupon discount and flag anything the API still lacks.

A frontend engineer needs to know what `final_amount` includes, when coupons are enabled, and whether the API returns a separate discount. The commit hash and database joins can stay in the engineering record. A database administrator investigating a slow query may need those table and index names. See the [Korean example](README.ko.md#출력-예시).

## Document types

| Document | Reader's task |
| --- | --- |
| Implementation guide | Check prerequisites and apply a feature |
| API guide | Connect screen actions to requests, responses, and errors |
| Findings and recommendations | Compare measured differences and choose a response |
| Specification changes | Identify what changed and what stayed the same |

For a personal record that preserves the troubleshooting process, use [bullet-notes](../bullet-style/README.md).

## Installation and invocation

Install the plugin in Claude Code.

```text
/plugin install wiki-brief --marketplace eyedroot/marketplace
```

In Codex, use `$wiki-brief:wiki-brief`. With the Claude Code plugin, use `/wiki-brief:wiki-brief`. Both read the same skill file. The [Codex policy](skills/wiki-brief/agents/openai.yaml) disables implicit invocation. The format applies only to the requested document. A references section or a separate explanation of omissions is available on request.
