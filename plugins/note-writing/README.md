# note-writing

[한국어](README.ko.md) · [Installation](../../README.md)

Use this skill to save a project record, turn research or HTML into a note, or fix a diagram that appears as text or a black box. It keeps the note readable in both Quiet and Obsidian. The plugin was called `obsidian-notes` before version 0.3.0.

## Note format

Use Markdown for text, tables, callouts and code. A fenced Mermaid block works well for a short flowchart. For a diagram that depends on color or placement, keep the editable SVG alongside a PNG with the same name. Embed the PNG with `![](Attachments/topic-flow.png)`.

In the [Quiet rendering checks](skills/note-writing/references/quiet.md), an SVG wiki embed appeared as literal text and HTML appeared as code. Obsidian's Reading view removes inline `<style>` blocks, so an SVG that uses CSS variables can lose its colors. A PNG keeps the diagram visible in both apps.

## Usage

```text
/plugin install note-writing --marketplace eyedroot/marketplace
```

After [installing the plugin](../../README.md), ask the agent to use `note-writing` with a target library and a task. For example, “Turn the completed migration plan into a note in the Project library. Include a diagram of the request flow.”

The [skill](skills/note-writing/SKILL.md) follows the library's existing frontmatter and attachment conventions. For completed work, it summarizes the change, the final decisions and the requirements that future edits must preserve. It uses the Quiet CLI for Quiet libraries. See `quiet-md` or `quiet skill` for CLI details.

If you still use the old Claude Code plugin, run `/plugin uninstall obsidian-notes@eyedroot` before installing `note-writing@eyedroot`.

## Diagram tools

Run the examples from [the skill directory](skills/note-writing). PNG conversion requires `rsvg-convert`, available on macOS through `brew install librsvg`.

```bash
python3 scripts/svg_scaffold.py --out /tmp/work/topic-flow.svg --kind sequence \
  --roles "User,Client,Auth server,API"
```

Edit the generated SVG, including its accessible label. Convert it to PNG, open the PNG and check the layout. Copy both files to the note's attachment directory.

```bash
python3 scripts/svg_to_png.py /tmp/work/topic-flow.svg
```

For an existing HTML document, extract the inline drawings before conversion. The extractor copies the CSS variables that the drawing uses.

```bash
python3 scripts/extract_svg.py source.html --out-dir /tmp/work --prefix topic
```

After saving the note, check embeds, frontmatter, emphasis and the SVG source. The checker also flags PNGs older than their SVG sources.

```bash
python3 scripts/check_note.py "/path/to/library/folder/note.md"
```

## References

- [Quiet](skills/note-writing/references/quiet.md) covers writing, properties, rendering and link resolution.
- [Obsidian](skills/note-writing/references/obsidian.md) covers callouts, embeds, Reading view and optional CSS snippets.
- [SVG patterns](skills/note-writing/references/svg-patterns.md) includes layouts for comparisons, sequences and system boundaries.
