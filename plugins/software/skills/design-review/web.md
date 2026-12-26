# Web checks

Run from the project root with Node.js 20 or later. Use the project’s playwright or playwright-core, falling back to playwright-core installed in the skill. Resolve the script relative to SKILL.md. This example assumes a local skill link. Omit --channel chrome for Playwright Chromium.

```bash
node ~/.agents/skills/design-review/scripts/check-web.cjs \
  --url http://localhost:3000 --channel chrome \
  --output ./artifacts/current --rules ./design-rules.json
```

Without --rules the script checks document overflow and captures screenshots. Adapt the JSON below. Each styles rule checks computed CSS on all matches. Each alignments selector must identify one element. Tolerances use CSS pixels.

```json
{
  "styles": [
    {"selector": ".card", "properties": {"paddingLeft": "16px", "rowGap": "8px", "letterSpacing": "normal"}}
  ],
  "alignments": [
    {"selectors": [".title", ".amount"], "edge": "left", "tolerance": 0.5}
  ]
}
```

- Use a fresh output directory for each run. It receives `viewport-<width>.png` for 360, 768 and 1440px and results.json. These are desktop browser widths. Test touch and mobile browsers separately.
- Add --baseline ./artifacts/approved to compare PNG bytes on the same browser and OS. Control time, animations, fonts, data and async readiness in project tests.
- Exit codes are 0 for success, 1 for differences and 2 for execution errors. Open captures to confirm the intended screen even after a pass.
