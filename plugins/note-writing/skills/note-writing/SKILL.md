---
name: note-writing
description: Write or edit Markdown notes in Quiet libraries and Obsidian vaults. Use for project records, plan backups, research summaries, HTML imports, diagrams that explain concepts or workflows, and missing, literal or black diagrams in notes. Keep editable SVG sources and embed PNG copies.
---

# Markdown notes for Quiet and Obsidian

1. Identify the library, app and a nearby note that demonstrates local conventions.
2. Choose the structure. For completed work, use the project record below.
3. Write Markdown. Use the Quiet CLI for a Quiet library.
4. Use Mermaid for a short flowchart. Where layout or color conveys meaning, draw a self-contained SVG, convert it to PNG and embed the PNG.
5. Inspect the rendered note and run the checker. State any checks you could not perform.

## Library and app

```bash
quiet ls
ls ~/Library/Mobile\ Documents/iCloud~md~obsidian/Documents/
```

Check the existing frontmatter fields, the attachment folder's spelling and case, and the final sections of neighboring notes. Follow the user's language and the library's conventions.

- For a folder with `.quiet`, read [Quiet](references/quiet.md). Write the note using `quiet`. Follow `quiet-md` and `quiet skill` for the CLI. Use this route even if the folder also has `.obsidian`.
- For an Obsidian-only vault, read [Obsidian](references/obsidian.md). Use the filesystem or Obsidian MCP.

Both apps render PNGs, Mermaid blocks and callouts. In Quiet 0.2.15, an SVG wiki embed appeared as literal text and HTML appeared as code. Obsidian renders standalone SVG files, but Reading view strips inline `<style>` and `<script>` elements. An inline SVG can turn black if its colors rely on the removed styles.

## Project record

Give a new reader the outcome within the first screen. Omit planning checklists, superseded decision tables and line numbers from the initial investigation. For a backup of the plan, keep the complete original as a linked attachment when preservation matters. Follow an explicit request for a verbatim copy.

Use noun phrases as headings and skip irrelevant sections.

1. **Changes**. Describe the before and after in up to three sentences.
2. **Flow**. Give one step per line.
3. **Decisions**. Use a table with one row per topic and columns for the final decision and reason.
4. **Data**. Record fields, names and indexes the reader needs to know.
5. **Constraints**. Identify external contracts and invariants that must hold.
6. **Remaining work**. Include only items worth revisiting.
7. **Appendix**. Include exact material such as runnable commands. Keep explanatory prose outside executable excerpts.

A 500-line plan may fit in a 120-line record. If the record is longer, look for planning details that no longer matter. In research notes, distinguish observations from inferences and group unresolved questions under a separate heading.

## Markdown

### Callouts

Give every callout a title. Quiet leaves the title blank otherwise. Use folding markers such as `> [!tip]-` only when the note can rely on Obsidian's behavior.

```markdown
> [!note] Background
> Include the purpose, evidence and verification date.

> [!warning] Limits
> Describe an important constraint.

> [!tip] Terminology
> Explain an easily confused term.
```

### Links, images and tables

- Link notes with `[[Note title]]`. If names collide, qualify the path as `[[Folder/Note title|Note title]]` to avoid Quiet's `ambiguous` error.
- Embed a diagram as `![](Attachments/topic-flow.png)`. Use `![[Attachments/topic-flow.png|600]]` to set the width.
- Use Markdown tables for values, mappings and glossaries. Reserve diagrams for relationships and order. Avoid duplicating the same information in both.

### Frontmatter

Follow the library's existing fields. The following example uses a title, status, date and tags.

```yaml
---
title: Document title
status: draft
created: 2026-07-28
tags:
  - project-name
  - ticket-number
---
```

Keep frontmatter separate from the body in `quiet new --md` and `quiet insert --md`. A literal YAML block becomes dividers and paragraphs. Use `quiet props` after creating the note. When using Obsidian MCP's `write_note`, pass frontmatter in its dedicated parameter.

### Emphasis next to punctuation

Obsidian follows the CommonMark delimiter rule. If punctuation immediately precedes the closing `**` and a letter follows it, the emphasis can fail. Quiet renders this case in bold. This often occurs when a Korean particle follows a parenthesized term. The same punctuation rule applies in English.

| Source | Obsidian result |
|---|---|
| `**re**start` | Bold |
| `**(re)**start` | Literal markers |
| `**(re)start**` | Bold |

Include the suffix in the emphasis, or insert a space where the language permits. The checker flags likely failures.

## Diagrams

Read [SVG layouts](references/svg-patterns.md) before drawing. For comparisons, align corresponding elements horizontally. For a sequence, number arrows along participant lifelines. For architecture, draw boundaries around components. Match each participant's box and outgoing arrows by color.

Work in a temporary directory. Run scripts from the skill directory.

```bash
python3 scripts/svg_scaffold.py --out /tmp/work/topic-flow.svg --kind sequence \
  --width 950 --height 520 --roles "Player,Server,Cache,Storage"
```

Edit the accessible label and replace the example content below the `Diagram content` marker. Keep the SVG self-contained so a browser or Obsidian can open it independently.

- Include `xmlns`, `viewBox`, `width` and `height`.
- Define colors in an internal `<style>` block with a `prefers-color-scheme: dark` override.
- Add a background rectangle. SVG defaults to transparency.
- Set a system font stack for `text`. An SVG file cannot rely on the note's font.
- Define arrowheads as markers in the same file's `<defs>`.

```bash
python3 scripts/svg_to_png.py /tmp/work/topic-flow.svg
```

The converter resolves CSS variables in a temporary copy before calling `rsvg-convert`. Passing unresolved colors to the renderer can produce a black or colorless image. The default PNG uses the light palette at 2×. PNGs cannot switch themes. Only create an extra dark copy when requested, using `--theme dark --out /tmp/work/topic-flow-dark.png`.

Open the PNG and check for overlaps and clipped lines. Copy only the finished SVG and PNG to the attachment folder, with the same basename in English kebab case. Include the topic to avoid filename collisions across notes. Keep the SVG for editing. The checker warns if the PNG is older than the source.

```bash
quiet insert "Folder/Note" --after '#12~abcd' --md '![](Attachments/topic-flow.png)'
```

Replace the example reference with the current block ID. Clean up only the test documents and files created for this task.

## HTML imports

Rewrite the body in Markdown with tables, callouts and fenced code. Extract inline SVGs, then convert them to PNGs using the steps above. Preserve the original HTML as an attachment and link it near the top of the note.

```bash
python3 scripts/extract_svg.py source.html --out-dir /tmp/work --prefix topic
```

## Verification

```bash
quiet render "Folder/Note#12~abcd" --section --png --out /tmp/work/render.png
python3 scripts/check_note.py "/path/to/library/folder/note.md"
```

Inspect the rendered PNG for literal embed markup, missing-file errors, frontmatter visible in the body and clipped tables. For the entire Quiet note, omit the block reference and `--section`. In an Obsidian-only vault, inspect Reading view when available or tell the user what still needs checking there. The script checks embeds, source freshness, SVG definitions, frontmatter and emphasis. It cannot inspect the rendered layout.
