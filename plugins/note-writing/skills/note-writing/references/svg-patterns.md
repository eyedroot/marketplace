# SVG diagram layouts

- [Dimensions and colors](#dimensions-and-colors)
- [Comparisons](#comparisons)
- [Sequences](#sequences)
- [System boundaries](#system-boundaries)
- [Troubleshooting](#troubleshooting)

## Dimensions and colors

Start at 900–950 pixels wide and let the content determine height. Give a sequence about 55–60 pixels per step. Set `viewBox`, `width` and `height` together for consistent sizing. Embed the PNG from `svg_to_png.py`. To adjust display width without regenerating the image, use `![[Attachments/topic-flow.png|800]]`.

| Scaffold class | Size | Purpose |
|---|---|---|
| `.head` | 12.5px bold | Participant name or panel title |
| `.lbl` | 12.5px | Main label |
| `.lbl-sm` | 11px | Arrow label |
| `.lbl-xs` | 10px | Supplementary note |

Text shrinks with the diagram. For mobile, aim for at least 12px, increase smaller scaffold sizes as needed and consider splitting a wide diagram.

When three or more participants interact, assign each a color and use it for the participant's box and outgoing arrows. The scaffold provides `--r1` through `--r4` and `--danger` for warnings. Append `-bg` for a matching background, such as `--r1-bg`.

## Comparisons

Use two panels for current and proposed behavior. Align corresponding elements at the same y-coordinate. For example, on a 920-pixel canvas, two 430-pixel panels at x=8 and x=482 leave a 44-pixel gap.

Use a dashed warning-colored outline for the problem and a solid accent outline for the proposed change.

```svg
<rect x="8" y="8" width="430" height="284" fill="var(--danger-bg)"
      stroke="var(--danger)" stroke-width="1" stroke-dasharray="4 3"/>
<text class="head" x="26" y="34" fill="var(--danger)">Current behavior</text>
<text class="lbl-xs" x="26" y="52" fill="var(--danger)">One-line summary</text>
```

Place up to four short outcomes near the bottom of each panel. Keep matching rows aligned.

```svg
<rect x="28" y="164" width="386" height="106" fill="none" stroke="var(--rule)"/>
<text class="lbl-sm" x="44" y="188" fill="var(--danger)">All permissions granted</text>
<text class="lbl-sm" x="44" y="209" fill="var(--danger)">No expiration</text>
```

## Sequences

Give each participant a vertical lifeline. Connect lifelines with numbered arrows.

### Coordinates

A four-participant layout on a 950-pixel canvas could use these values.

| Element | Position or size |
|---|---|
| Lane header | y=14, height 46, width 140 |
| Lane centers | x=100, 342, 584, 845 |
| Lifelines | Dashed from y=60 to the bottom, opacity 0.55 |
| First step | y=100 |
| Step interval | 55–60 pixels, with 60 for two-line labels |

Smaller intervals can overlap the labels above and below each arrow. Consider two diagrams for more than ten steps.

### A single step

Center the step number on the sender's lifeline. Add an arrow, a label above and an optional note below.

```svg
<circle cx="100" cy="100" r="9" fill="var(--r1)"/>
<text class="num" x="100" y="104" text-anchor="middle">1</text>
<line x1="112" y1="100" x2="334" y2="100" stroke="var(--r1)" stroke-width="1.8"
      marker-end="url(#a1)"/>
<text class="lbl-sm" x="223" y="92" text-anchor="middle" fill="var(--ink)">Select Connect</text>
<text class="lbl-xs" x="223" y="118" text-anchor="middle" fill="var(--r1)">Optional context</text>
```

Stop 8 pixels before the target lifeline (`x2 = 342 - 8`) to leave room for the arrowhead.

### Local work

Show internal processing with an arrow that loops back to its own lifeline.

```svg
<path d="M 354 148 h 40 v 26 h -40" fill="none" stroke="var(--r2)"
      stroke-width="1.8" marker-end="url(#a2)"/>
<text class="lbl-sm" x="404" y="146" fill="var(--ink)">Prepare the request</text>
```

### Emphasis

Increase the stroke width to 2.2 or use the warning color for an annotation. Reserve this treatment for one or two steps.

## System boundaries

Group components by ownership. A dashed rectangle separates the system from external participants.

```svg
<rect x="26" y="130" width="150" height="120" fill="var(--r2-bg)"
      stroke="var(--r2)" stroke-width="1.5"/>
<rect x="236" y="26" width="640" height="348" fill="none"
      stroke="var(--rule)" stroke-width="1.5" stroke-dasharray="6 4"/>
<text class="lbl-xs" x="252" y="46" fill="var(--ink-faint)">Internal services</text>
```

Within each box, show the component name and stack above a divider and its responsibilities below.

```svg
<rect x="266" y="76" width="230" height="128" fill="var(--r3-bg)"
      stroke="var(--r3)" stroke-width="2"/>
<text class="head" x="381" y="102" text-anchor="middle" fill="var(--r3)">Auth server</text>
<text class="lbl-xs" x="381" y="124" text-anchor="middle" fill="var(--r3)">Laravel 12</text>
<line x1="286" y1="136" x2="476" y2="136" stroke="var(--r3)" stroke-width="0.8" opacity="0.5"/>
<text class="lbl-xs" x="286" y="154" fill="var(--ink-soft)">Sign-in</text>
<text class="lbl-xs" x="286" y="171" fill="var(--ink-soft)">Session management</text>
```

Use solid lines for requests and dashed ones for dependencies or trust relationships. Route around intervening boxes with a quadratic Bézier curve when a straight line would cross them.

```svg
<path d="M 180 210 q 200 130 410 100" fill="none" stroke="var(--r2)"
      stroke-width="1.8" marker-end="url(#a2)"/>
```

## Troubleshooting

- **Black rectangles or missing colors**. Check that the SVG defines each color variable in its own `<style>`. Obsidian strips style blocks from inline HTML. Save a standalone SVG and convert it through `svg_to_png.py` to resolve colors before rendering.
- **Unexpected serif type**. Define `text{font-family:…}` inside the SVG. Use a system font stack because document styles and web fonts may be unavailable.
- **Invalid XML comments**. Two consecutive hyphens are illegal in an XML comment. Put CSS variable names in `<desc>` instead.
- **Missing arrowheads**. Check that the ID in `marker-end="url(#a1)"` exists in the same file's `<defs>`. Marker IDs are local to a standalone SVG.
- **Background clashes**. Add a background rectangle with `var(--card)` to avoid transparency showing the note's background.
- **Small text on phones**. Keep the width at or below 900 pixels, increase type sizes or split the drawing.
- **Labels crossing lifelines**. For an arrow spanning multiple lanes, center the label within a clear segment. Inspect the exported PNG before embedding it.
