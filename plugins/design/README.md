# design

[한국어](README.ko.md) · [Installation](../../README.md)

| Request | Skill | Result |
| --- | --- | --- |
| Define visual rules for a billing app. | [design-init](skills/design-init/SKILL.md) | Product [DESIGN.md](skills/design-init/assets/DESIGN.md) and theme tokens |
| Adjust spacing and tracking on the payment card. | [design-system](skills/design-system/SKILL.md) | UI changes using existing tokens and rendered checks |
| Check for clipped headings on narrow screens. | [design-review](skills/design-review/SKILL.md) | Visual evidence, with no edits in review-only mode |

## Local setup

Run from the repository root. Existing links and directories are preserved.

```bash
for base in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$base"
  for skill in design-init design-system design-review; do
    target="$base/$skill"
    if [ ! -e "$target" ] && [ ! -L "$target" ]; then
      ln -s "$PWD/plugins/design/skills/$skill" "$target"
    fi
  done
done
npm ci --prefix plugins/design/skills/design-review --ignore-scripts
```

Start a new session. To reinforce automatic selection, add this rule to your project instructions.

> Use design-init for initial product rules and tokens. Read design-system before building or changing UI. Use design-review after changes and for visual reviews. Respect static and read-only scope. Skip non-UI tasks.

## Claude Code

Use the marketplace instead of local links for the design: namespace.

```text
/plugin install design --marketplace eyedroot/marketplace
```

## Web checks

See [web checks](skills/design-review/web.md) for commands and rule formats. With Node.js 20+, Chrome and dependencies installed, run the following from the repository root.

```bash
node plugins/design/tests/check-web.test.cjs
```
