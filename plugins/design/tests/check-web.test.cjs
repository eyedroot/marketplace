const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawn, spawnSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');

const root = fs.mkdtempSync(path.join(os.tmpdir(), 'design-review-'));
const script = path.resolve(__dirname, '../skills/design-review/scripts/check-web.cjs');
const fixture = path.join(root, 'fixture.html');
const rules = path.join(root, 'rules.json');
const project = process.env.DESIGN_REVIEW_PROJECT || process.cwd();
const content = (broken) => `<!doctype html><html lang="ko"><meta charset="utf-8"><style>
body{margin:0} section{display:grid;gap:${broken ? 6 : 8}px;padding:16px;letter-spacing:${broken ? '-0.7px' : 'normal'};font:16px/1.5 system-ui}
${broken ? 'strong{white-space:nowrap}.description{margin-left:3px}' : ''}</style>
<section><strong class="title">해외 결제 수수료와 환불 금액을 반영한 이번 달 최종 정산 내역</strong><span class="description">지급 예정 금액</span></section></html>`;
fs.writeFileSync(fixture, content(false));
fs.writeFileSync(rules, JSON.stringify({ styles: [{ selector: 'section', properties: { paddingLeft: '16px', rowGap: '8px', letterSpacing: 'normal' } }], alignments: [{ selectors: ['.title', '.description'], edge: 'left' }] }));
const url = pathToFileURL(fixture).href;
const runUrl = (target, ...args) => spawnSync(process.execPath, [script, '--url', target, '--channel', 'chrome', ...args], { cwd: project, encoding: 'utf8' });
const run = (...args) => runUrl(url, ...args);
let server;
try {
  const baseline = path.join(root, 'baseline');
  let result = run('--output', baseline, '--rules', rules);
  assert.equal(result.status, 0, result.stderr + result.stdout);
  assert.equal(JSON.parse(result.stdout).length, 3);
  const original = fs.readFileSync(path.join(baseline, 'viewport-360.png'));
  result = run('--output', path.join(root, 'matching'), '--rules', rules, '--baseline', baseline);
  assert.equal(result.status, 0, result.stderr + result.stdout);
  fs.writeFileSync(fixture, content(true));
  result = run('--output', path.join(root, 'broken'), '--rules', rules, '--baseline', baseline);
  assert.equal(result.status, 1, result.stderr + result.stdout);
  const broken = JSON.parse(result.stdout);
  assert.match(broken[0].failures.join('\n'), /Horizontal overflow/);
  assert.match(broken[0].failures.join('\n'), /letterSpacing/);
  assert.match(broken[0].failures.join('\n'), /rowGap/);
  assert.match(broken[0].failures.join('\n'), /Alignment left/);
  assert.match(broken[0].failures.join('\n'), /Screenshot differs/);
  assert.deepEqual(fs.readFileSync(path.join(baseline, 'viewport-360.png')), original);
  result = run('--output', baseline, '--baseline', baseline);
  assert.equal(result.status, 2, result.stderr + result.stdout);
  assert.deepEqual(fs.readFileSync(path.join(baseline, 'viewport-360.png')), original);
  fs.writeFileSync(rules, JSON.stringify({ alignments: [{ selectors: ['.title', '.absent'], edge: 'left' }] }));
  result = run('--output', path.join(root, 'missing'), '--rules', rules);
  assert.equal(result.status, 1, result.stderr + result.stdout);
  assert.match(result.stdout, /matched 0 elements/);
  const portFile = path.join(root, 'port');
  server = spawn(process.execPath, ['-e', `const http = require('node:http'); const fs = require('node:fs'); const server = http.createServer((req, res) => { res.writeHead(req.url === '/500' ? 500 : 404); res.end('error'); }); server.listen(0, '127.0.0.1', () => fs.writeFileSync(process.argv[1], String(server.address().port)));`, portFile], { stdio: 'ignore' });
  for (let i = 0; i < 100 && !fs.existsSync(portFile); i++) Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 50);
  assert.ok(fs.existsSync(portFile), 'Test server failed to start');
  const port = fs.readFileSync(portFile, 'utf8');
  for (const status of [404, 500]) {
    result = runUrl(`http://127.0.0.1:${port}/${status}`, '--output', path.join(root, `http-${status}`));
    assert.equal(result.status, 1, result.stderr + result.stdout);
    assert.match(result.stdout, new RegExp(`HTTP ${status}`));
  }
  console.log('check-web tests passed');
} finally { if (server) server.kill(); fs.rmSync(root, { recursive: true, force: true }); }
