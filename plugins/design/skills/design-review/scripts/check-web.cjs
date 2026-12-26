#!/usr/bin/env node
const fs = require('node:fs');
const path = require('node:path');
const { createRequire } = require('node:module');

function parseArgs(args) {
  const options = {};
  const allowed = new Set(['url', 'output', 'rules', 'baseline', 'channel']);
  for (let i = 0; i < args.length; i += 2) {
    const key = args[i].replace(/^--/, '');
    if (!args[i].startsWith('--') || !allowed.has(key) || !args[i + 1] || args[i + 1].startsWith('--') || options[key]) {
      throw new Error(`Invalid argument: ${args[i]}`);
    }
    options[key] = args[i + 1];
  }
  if (!options.url || !options.output) throw new Error('Required: --url <url> --output <directory>');
  const url = new URL(options.url);
  if (!['http:', 'https:', 'file:'].includes(url.protocol)) throw new Error('URL must use http, https, or file');
  return options;
}

function loadBrowser() {
  const projectRequire = createRequire(path.join(process.cwd(), '__design_review__.js'));
  for (const name of ['playwright', 'playwright-core']) {
    try { return projectRequire(name).chromium; }
    catch (error) { if (error.code !== 'MODULE_NOT_FOUND' || !error.message.includes(`'${name}'`)) throw error; }
  }
  try { return require('playwright-core').chromium; }
  catch (error) { if (error.code !== 'MODULE_NOT_FOUND' || !error.message.includes("'playwright-core'")) throw error; }
  throw new Error('Install playwright or playwright-core in the current project or playwright-core in the design-review skill');
}

function validateRules(rules) {
  if (!rules || typeof rules !== 'object' || Array.isArray(rules)) throw new Error('Rules must be a JSON object');
  if (rules.styles !== undefined && !Array.isArray(rules.styles)) throw new Error('styles must be an array');
  if (rules.alignments !== undefined && !Array.isArray(rules.alignments)) throw new Error('alignments must be an array');
  for (const rule of rules.styles || []) {
    if (typeof rule.selector !== 'string' || !rule.selector || !rule.properties || typeof rule.properties !== 'object' || Array.isArray(rule.properties) || !Object.keys(rule.properties).length || Object.values(rule.properties).some(value => typeof value !== 'string')) throw new Error('Invalid style rule');
  }
  for (const rule of rules.alignments || []) {
    if (!Array.isArray(rule.selectors) || rule.selectors.length < 2 || rule.selectors.some(selector => typeof selector !== 'string' || !selector) || !['left', 'right', 'top', 'bottom'].includes(rule.edge) || (rule.tolerance !== undefined && (!Number.isFinite(rule.tolerance) || rule.tolerance < 0))) throw new Error('Invalid alignment rule');
  }
}

function writeOutput(filename, contents) {
  const temporary = `${filename}.${process.pid}.tmp`;
  fs.writeFileSync(temporary, contents, { flag: 'wx' });
  try { fs.renameSync(temporary, filename); }
  finally { if (fs.existsSync(temporary)) fs.unlinkSync(temporary); }
}

async function main() {
  const options = parseArgs(process.argv.slice(2));
  const rules = options.rules ? JSON.parse(fs.readFileSync(options.rules, 'utf8')) : {};
  validateRules(rules);
  const output = path.resolve(options.output);
  const baseline = options.baseline && fs.realpathSync(options.baseline);
  fs.mkdirSync(output, { recursive: true });
  if (baseline && fs.realpathSync(output) === baseline) throw new Error('Output and baseline directories must differ');
  const chromium = loadBrowser();
  const browser = await chromium.launch(options.channel ? { channel: options.channel } : {});
  const results = [];
  try {
    for (const width of [360, 768, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: 1 });
      try {
        const response = await page.goto(options.url, { waitUntil: 'load' });
        await page.evaluate(() => document.fonts.ready);
        const failures = await page.evaluate((rules) => {
          const errors = [];
          const overflow = Math.max(document.documentElement.scrollWidth, document.body?.scrollWidth || 0) - innerWidth;
          if (overflow > 0) errors.push(`Horizontal overflow: ${overflow}px`);
          for (const rule of rules.styles || []) {
            const elements = document.querySelectorAll(rule.selector);
            if (!elements.length) { errors.push(`Missing selector: ${rule.selector}`); continue; }
            for (const [index, element] of [...elements].entries()) {
              const style = getComputedStyle(element);
              for (const [property, expected] of Object.entries(rule.properties)) {
                const actual = property.startsWith('--') || property.includes('-') ? style.getPropertyValue(property).trim() : style[property];
                if (actual !== expected) errors.push(`${rule.selector}[${index}] ${property}: expected ${expected}, got ${actual}`);
              }
            }
          }
          for (const rule of rules.alignments || []) {
            const positions = [];
            for (const selector of rule.selectors) {
              const elements = document.querySelectorAll(selector);
              if (elements.length !== 1) { errors.push(`Alignment selector ${selector} matched ${elements.length} elements, expected 1`); continue; }
              positions.push(elements[0].getBoundingClientRect()[rule.edge]);
            }
            if (positions.length === rule.selectors.length && Math.max(...positions) - Math.min(...positions) > (rule.tolerance ?? 0.5)) errors.push(`Alignment ${rule.edge}: ${rule.selectors.join(', ')} differ by ${Math.max(...positions) - Math.min(...positions)}px`);
          }
          return errors;
        }, rules);
        if (response && !response.ok()) failures.push(`HTTP ${response.status()}: ${options.url}`);
        const name = `viewport-${width}.png`;
        const screenshot = await page.screenshot({ fullPage: true, animations: 'disabled' });
        const outputPath = path.join(output, name);
        writeOutput(outputPath, screenshot);
        if (baseline) {
          const baselinePath = path.join(baseline, name);
          if (!fs.existsSync(baselinePath)) failures.push(`Missing baseline: ${name}`);
          else if (!screenshot.equals(fs.readFileSync(baselinePath))) failures.push(`Screenshot differs from baseline: ${name}`);
        }
        results.push({ width, height: 900, screenshot: outputPath, failures });
      } finally { await page.close(); }
    }
  } finally { await browser.close(); }
  writeOutput(path.join(output, 'results.json'), JSON.stringify(results, null, 2) + '\n');
  process.stdout.write(JSON.stringify(results, null, 2) + '\n');
  if (results.some(result => result.failures.length)) process.exitCode = 1;
}

main().catch(error => { console.error(error.message); process.exitCode = 2; });
