# Quiet notes

Consult `quiet-md` and `quiet skill` for the full CLI. The rendering observations below come from temporary Markdown documents on macOS with Quiet 0.2.15 on 2026-12-21. Repeat the rendering check if a later version behaves differently.

- [Writing a note](#writing-a-note)
- [Rendering observations](#rendering-observations)
- [Frontmatter](#frontmatter)
- [Images](#images)
- [Links](#links)
- [Permissions](#permissions)
- [Rendering check](#rendering-check)

## Writing a note

```bash
quiet ls
quiet outline "Library/Project/Existing note"
quiet new "Note title" --in "Library/Project" --kind md --md - < body.md
quiet props "Library/Project/Note title" --yaml $'title: Note title\nstatus: reference\ncreated: 2026-12-21\ntags:\n  - a\n  - b'
quiet outline "Library/Project/Note title"
quiet insert "Library/Project/Note title" --after '#12~abcd' --md '![](Attachments/topic-flow.png)'
quiet render "Library/Project/Note title" --png --out /tmp/work/render.png
```

- Use `--kind md` for Markdown folders. Quiet's default XML format cannot be opened as a Markdown note in Obsidian.
- Look for `created …` or `saved … rev OLD → NEW` to confirm a write.
- Replace sample block references such as `#12~abcd` with current ones. Read `quiet outline` or `quiet blocks` again after inserting, deleting or moving a block.
- Each edit adds a revision. Group multiple block moves or deletions in one `quiet run` script.

## Rendering observations

| Body source | Quiet 0.2.15 |
|---|---|
| `![](Attachments/x.png)` | Image, saved as `![[Attachments/x.png]]` |
| `![[Attachments/x.png\|300]]` | Image at 300 pixels wide |
| `![[Attachments/x.svg]]` | Literal text |
| `![](Attachments/x.svg)` | Image block with a rewritten `../../Attachments/…` path and a missing-file error |
| `> [!warning] Title` | Callout with an icon and color |
| `> [!danger]` without a title | Blank title, first body line in the title position |
| `> [!tip]- Title` | Expanded callout in the capture. Interactive folding was unverified. |
| Fenced `mermaid` block | Diagram |
| `<div style="…">…</div>` | HTML code block |
| Bold term ending in parentheses immediately followed by a Korean particle | Bold in Quiet, literal markers in Obsidian |
| Leading `---` frontmatter in the body | Dividers, paragraphs and lists |

## Frontmatter

`quiet new --md` and `quiet insert --md` accept body Markdown. Set properties after creation.

```bash
quiet props "Note" --yaml $'title: Title\nstatus: reference\ncreated: 2026-12-21\ntags:\n  - video\n  - vod'
quiet props "Note" --set status=archived
quiet props "Note" --add tags=cdn
```

The properties appear in a YAML block at the top of the saved Markdown file. Obsidian can read them too. If YAML was accidentally inserted into the body, inspect `quiet blocks "Note"`, remove only the corresponding divider, text and bullet blocks, then apply `quiet props`.

## Images

Embed the PNG. Keep the matching editable SVG in the same directory. Copy both image files into the existing attachment folder, commonly `Attachments/` beside the note. Place the image directly after the paragraph that introduces it.

```bash
quiet insert "Note" --after '#9~9pn3' --md '![](Attachments/topic-compare.png)'
quiet blocks "Note"
quiet move "Note#9~vzt2" --after '#10~9pn3'
```

Check that Quiet identifies the new block as `image`. A `text` block means the embed failed. Use `quiet move` only if the block needs repositioning.

## Links

Quiet resolves `[[Note title]]` within the current top-level folder first, then searches other folders. Verify the destination with `quiet find "partial title"` or `quiet ls --paths`. Duplicate titles can abort the whole create operation with `error[ambiguous]`. Choose the correct candidate and retry with a qualified path such as `[[Library/Project/Note title|Note title]]`.

## Permissions

A library may live outside the working repository, including in iCloud. If `quiet new` fails with `error[io]: Operation not permitted`, check the target and sandbox permissions. When permitted, retry only the requested write with the required access and disclose the retry. Read commands such as `quiet ls`, `outline`, `read` and `find` worked inside the tested sandbox.

## Rendering check

Use a temporary test folder and a unique note name. Verify that the example path does not already exist.

```bash
quiet new "zz-render-probe" --in "Test/Work" --kind md --md - < probe.md
quiet render "Test/Work/zz-render-probe" --png --out /tmp/work/probe.png
quiet rm "Test/Work/zz-render-probe"
```

The last command moves the probe to the trash. Clean up only images created for the probe. If the results differ, record the tested version and date with the new observations.
