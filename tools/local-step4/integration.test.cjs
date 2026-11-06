const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const vm = require('node:vm');
const { spawn } = require('node:child_process');
const { createServer, cloudRequest, MODEL } = require('./server.cjs');
const Pipeline = require('./pipeline.js');
const packet = { requirements: 'Add two numbers', design: 'Use addition', code: 'def add(a,b): return a-b', manual: 'add(2,3) returns 5', sanitized: true };
const python = path.resolve(__dirname, '../../phi-worker/.venv/Scripts/python.exe');
function processRun(args, cwd) {
  return new Promise(resolve => {
    const proc = spawn(python, args, { cwd, env: { ...process.env, PYTHONUTF8: '1' }, windowsHide: true });
    let text = ''; proc.stdout.on('data', d => text += d); proc.stderr.on('data', d => text += d);
    proc.on('exit', code => resolve({ code, text }));
  });
}
test('cloud gates, complete source forwarding, terminal reason checks and no secret in URL', async () => {
  let calls = 0;
  const invoke = async (url, options) => {
    calls++;
    assert.ok(!url.includes('synthetic-key'));
    const body = JSON.parse(options.body);
    if (calls === 1) assert.ok(body.messages[0].content.includes('Z'.repeat(900)));
    return { ok: true, json: async () => ({ choices: [{ finish_reason: 'stop', message: { content: 'raw code' } }] }) };
  };
  const p = { ...packet, design: 'Z'.repeat(900), step: 2, model: 'synthetic-model', cloudApproved: true };
  await assert.rejects(cloudRequest({ ...p, cloudApproved: false }, 'synthetic-key', invoke));
  await assert.rejects(cloudRequest({ ...p, sanitized: false }, 'synthetic-key', invoke));
  assert.equal(calls, 0);
  assert.equal((await cloudRequest(p, 'synthetic-key', invoke)).text, 'raw code');
  await assert.rejects(cloudRequest(p, 'synthetic-key', async () => ({ ok: false, status: 401 })));
  await assert.rejects(cloudRequest(p, 'synthetic-key', async () => ({ ok: true, json: async () => ({ choices: [{ finish_reason: 'length', message: { content: 'partial' } }] }) })));
});
test('n8n workflow references resolve; input checks and URL restrictions fail closed', () => {
  const flow = Pipeline.buildWorkflow();
  const names = new Set(flow.nodes.map(n => n.name));
  for (const node of flow.nodes) assert.equal(node.credentials, undefined, 'Default local export must not contain invalid empty credential references');
  const { NodeHelpers } = require('n8n-workflow');
  const webhook = flow.nodes.find(n => n.name === 'Studio Webhook');
  assert.equal(NodeHelpers.getNodeWebhookPath(flow.id, webhook, webhook.parameters.path, true, false), 'tri-ai-pipeline');
  for (const [name, branches] of Object.entries(flow.connections)) {
    assert.ok(names.has(name));
    for (const links of branches.main) for (const link of links || []) assert.ok(names.has(link.node));
  }
  assert.equal(flow.settings.saveDataSuccessExecution, 'none');
  assert.equal(flow.settings.saveDataErrorExecution, 'none');
  assert.equal(flow.settings.saveManualExecutions, false);
  assert.ok(!JSON.stringify(flow).includes('host.docker.internal'));
  for (const url of ['https://example.com', 'http://127.0.0.1:5678/webhook/tri-ai-pipeline?secret=x', 'http://127.0.0.1:5678/rest/settings', 'http://evil@127.0.0.1:5678/webhook/tri-ai-pipeline']) assert.throws(() => Pipeline.webhookUrl(url));
  assert.equal(Pipeline.webhookUrl('http://localhost:5678/webhook/tri-ai-pipeline'), 'http://127.0.0.1:5678/webhook/tri-ai-pipeline');
  const node = flow.nodes.find(n => n.name === 'Input');
  const evaluate = body => vm.runInNewContext('(function(){' + node.parameters.jsCode + '})()', { $input: { first: () => ({ json: { body } }) } });
  assert.equal(evaluate({ ping: true })[0].json.ping, true);
  assert.throws(() => evaluate({ ...packet, mode: 'cloud' }));
  assert.throws(() => evaluate({ ...packet, code: '' }));
  assert.equal(evaluate(packet)[0].json.code, packet.code);
});
test('Python exported client uses bridge, persistent candidates, dedup, and failure exits', async t => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'studio-python-'));
  let mode = 'ok'; let cloudCalls = 0;
  const call = async (route, body) => {
    if (route === 'tags') return { models: [{ name: MODEL }] };
    if (route === 'show') return {};
    if (mode === 'offline') throw Error('offline fixture');
    assert.deepEqual(JSON.parse(body.messages[1].content), Object.fromEntries(Pipeline.fields.map(k => [k, packet[k]])));
    return { done: true, done_reason: 'stop', message: { content: 'Addition mismatch; tests not executed.' } };
  };
  const base = 'http://127.0.0.1:18766';
  const server = createServer({ call, dataDir: dir, origin: base, fetcher: async () => { cloudCalls++; throw Error('Unexpected cloud request'); } });
  await new Promise(resolve => server.listen(18766, '127.0.0.1', resolve));
  t.after(async () => { await new Promise(resolve => server.close(resolve)); fs.rmSync(dir, { recursive: true, force: true }); });
  fs.writeFileSync(path.join(dir, 'packet.json'), JSON.stringify(packet));
  const launcher = 'import importlib.util,sys; s=importlib.util.spec_from_file_location("runner",sys.argv.pop(1)); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); m.BASE="' + base + '"; raise SystemExit(m.main())';
  const run = flags => processRun(['-c', launcher, path.join(__dirname, 'multi_ai_runner.py'), '--input', 'packet.json', '--output-dir', 'out', ...flags], dir);
  assert.notEqual((await run([])).code, 0);
  let result = await run(['--sanitized']); assert.equal(result.code, 0, result.text);
  assert.equal(fs.existsSync(path.join(dir, 'candidates.jsonl')), false);
  result = await run(['--sanitized', '--save-candidate']); assert.equal(result.code, 0, result.text);
  result = await run(['--sanitized', '--save-candidate']); assert.equal(result.code, 0, result.text);
  const rows = fs.readFileSync(path.join(dir, 'candidates.jsonl'), 'utf8').trim().split('\n').map(JSON.parse);
  assert.equal(rows.length, 1); assert.equal(rows[0].metadata.training_approved, false);
  assert.ok(fs.readFileSync(path.join(dir, 'out/4_local_llm_training_dataset.jsonl'), 'utf8').endsWith('\n'));
  mode = 'offline'; result = await run(['--sanitized', '--save-candidate']); assert.notEqual(result.code, 0);
  assert.equal(fs.readFileSync(path.join(dir, 'candidates.jsonl'), 'utf8').trim().split('\n').length, 1);
  assert.equal(cloudCalls, 0);
});
test('studio has no CDN, key persistence, hidden auto pipeline, or raw title HTML insertion', () => {
  const html = fs.readFileSync(path.join(__dirname, 'studio.html'), 'utf8');
  const js = fs.readFileSync(path.join(__dirname, 'studio.js'), 'utf8');
  const ui = fs.readFileSync(path.join(__dirname, 'studio-ui.js'), 'utf8');
  assert.ok(!/cdn\.tailwind|fonts\.google/.test(html));
  assert.ok(!/localStorage\.setItem|sessionStorage\.setItem/.test(js));
  assert.ok(!/innerHTML/.test(js));
  assert.ok(!ui.includes('+ proj.name +'));
  assert.ok(ui.includes('escapeHTML(proj.name)'));
  assert.ok(!js.includes('executeFullPipeline();'));
  assert.ok(js.includes('[1, 2, 3, 4].map'));
});
test('standalone HTML contains valid scripts and byte-identical Python and n8n exports', () => {
  const html = fs.readFileSync(path.join(__dirname, 'tri_ai_pipeline_studio_gemini_codex_claude.html'), 'utf8');
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(match => match[1]);
  assert.equal(scripts.length, 3);
  for (const script of scripts) new vm.Script(script);
  const match = scripts[2].match(/^window\.STUDIO_PYTHON_SOURCE = (.*);\n/);
  assert.ok(match);
  assert.equal(JSON.parse(match[1]), fs.readFileSync(path.join(__dirname, 'multi_ai_runner.py'), 'utf8'));
  assert.deepEqual(JSON.parse(fs.readFileSync(path.join(__dirname, 'tri_ai_n8n_workflow.json'), 'utf8')), Pipeline.buildWorkflow());
  assert.ok(!/<(?:script|link)[^>]*(?:src|href)="https?:/.test(html));
});
