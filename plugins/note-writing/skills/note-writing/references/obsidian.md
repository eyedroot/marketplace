# Obsidian notes

For a library shared with Quiet, follow [Quiet](quiet.md) first and embed PNGs.

- [Callouts](#callouts)
- [Links and embeds](#links-and-embeds)
- [Frontmatter](#frontmatter)
- [Reading view](#reading-view)
- [Markdown edge cases](#markdown-edge-cases)
- [Vaults and attachments](#vaults-and-attachments)
- [CSS snippets](#css-snippets)

## Callouts

Callouts inherit the theme and support folding.

```markdown
> [!info] Background
> Note body

> [!warning]- Collapsed by default
> Use a minus sign to start collapsed and a plus sign to start expanded.

> [!tip]
> Obsidian uses the type as the title when no title is supplied.
```

| Type and aliases | Usual color | Purpose |
|---|---|---|
| `note` | Blue | General note |
| `abstract` `summary` `tldr` | Teal | Summary |
| `info` | Blue | Background or purpose |
| `todo` | Blue | Task |
| `tip` `hint` `important` | Teal | Practical advice |
| `success` `check` `done` | Green | Completion or passing check |
| `question` `help` `faq` | Yellow | Open question |
| `warning` `caution` `attention` | Orange | Constraint |
| `failure` `fail` `missing` | Red | Failure |
| `danger` `error` | Red | Hazard |
| `bug` | Red | Known defect |
| `example` | Purple | Example |
| `quote` `cite` | Gray | Quotation |

Prefix every line of a nested table, code block or list with `>`.

## Links and embeds

```markdown
[[Note title]]
[[Note title|Display name]]
[[Note title#Section]]
![[Note title]]
![[figure.png]]
![[figure.png|600]]
![[document.pdf#page=3]]
[Open original](attachments/source.html)
```

The first three examples link to a note, an alias and a heading. A leading exclamation mark embeds a note, image or PDF page. A numeric image suffix sets its width in pixels. The last link opens the attachment in its default app.

A bare filename in `![[...]]` can match files across the vault. Use topic prefixes like `oauth-flow.png` to prevent collisions.

## Frontmatter

```yaml
---
title: Document title
status: draft
created: 2026-07-28
tags:
  - project-name
  - ticket-number
aliases:
  - Alternate title
cssclasses:
  - wide-table
---
```

- Use a list or `tags: [a, b]`. A space-separated value can become one tag.
- Keep dates in `YYYY-MM-DD` format. Quoting may turn them into strings and change sorting.
- Quote values containing a colon or `#`.
- In Obsidian MCP's `write_note`, use the frontmatter parameter. YAML in the body can appear as plain text, leaving tags unrecognized.

## Reading view

Obsidian renders HTML but strips `<style>`, `<script>` and event attributes such as `onclick`. Losing color variables defined in `<style>` can leave inline SVGs black.

Elements such as `<div>`, `<span>`, `<table>`, `<details>` and supported `<iframe>` embeds can survive. Inline `style="..."` attributes can supply simple colors. Media queries and pseudo-classes need a stylesheet, so keep diagrams in separate files.

## Markdown edge cases

- **HTML blocks**. A blank line can end a block and expose the following tags as text. Keep a necessary HTML block contiguous.
- **Emphasis**. A closing `**` between punctuation and a letter fails CommonMark's right-flanking rule. This often happens with Korean particles after parenthetical terms. `**re**start` works and `**(re)**start` fails. Use `**(re)start**` or add a space after the closing marker.
- **Table cells**. Escape a literal pipe as `\|`, including pipes in aliases.
- **List items**. Align a nested code fence with the item's content. Too little indentation breaks the list.
- **Wiki links**. Avoid `[[`, `]]`, `|`, `#` and `^` in note titles. They have syntactic meanings.

## Vaults and attachments

The directory containing `.obsidian` is the vault root. If its location is unknown, check the relevant parent directory. These commands cover common macOS locations.

```bash
ls ~/Library/Mobile\ Documents/iCloud~md~obsidian/Documents/
find ~ -maxdepth 4 -type d -name ".obsidian" 2>/dev/null
```

Use the existing attachment convention. Many vaults use an `attachments/` subfolder beside the note. Check the attachment location in Settings → Files and links.

Direct file writes work well for long notes in Obsidian-only vaults. Obsidian detects file changes. With MCP, separate properties from the body. iCloud may take time to sync the note and attachments to other devices.

## CSS snippets

If an existing layout must retain its HTML, an optional snippet lives at `<vault>/.obsidian/snippets/name.css`. It requires enabling in Settings → Appearance → CSS snippets on each relevant installation. Prefer native Markdown when the snippet cannot be relied on.

Scope selectors to a container to avoid changing headings throughout the vault. Target `body.theme-dark` because Obsidian's active theme may differ from the operating system setting.

```css
.my-guide h2 { font-size: 24px; }
.my-guide { --ink: #14202e; }
body.theme-dark .my-guide { --ink: #dfe6e8; }
```

Attach the class in the note's frontmatter.

```yaml
---
cssclasses:
  - my-guide
---
```
