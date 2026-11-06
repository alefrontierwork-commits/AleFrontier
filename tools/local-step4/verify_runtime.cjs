// Isolated synthetic fixtures: never load production credentials or candidate data.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { spawn } = require('node:child_process');
const { createServer, ollama, MODEL } = require('./server.cjs');
const { buildWorkflow } = require('./pipeline.js');
const root = path.join(__dirname, 'verification', 'runtime-' + Date.now());
fs.mkdirSync(root, { recursive: true });
const cli = path.join(__dirname, 'node_modules/n8n/bin/n8n');
const python = path.resolve(__dirname, '../../phi-worker/.venv/Scripts/python.exe');
const env = { ...process.env, N8N_USER_FOLDER: root, N8N_LISTEN_ADDRESS: '127.0.0.1', N8N_HOST: '127.0.0.1', N8N_PORT: '5678', N8N_PROTOCOL: 'http', N8N_DIAGNOSTICS_ENABLED: 'false', N8N_VERSION_NOTIFICATIONS_ENABLED: 'false', N8N_TEMPLATES_ENABLED: 'false', N8N_COMMUNITY_PACKAGES_ENABLED: 'false', N8N_PERSONALIZATION_ENABLED: 'false', N8N_LICENSE_AUTO_RENEW_ENABLED: 'false', N8N_BLOCK_ENV_ACCESS_IN_NODE: 'true', N8N_RUNNERS_BROKER_LISTEN_ADDRESS: '127.0.0.1', EXECUTIONS_DATA_SAVE_ON_ERROR: 'none', EXECUTIONS_DATA_SAVE_ON_SUCCESS: 'none', EXECUTIONS_DATA_SAVE_MANUAL_EXECUTIONS: 'false', EXECUTIONS_DATA_SAVE_ON_PROGRESS: 'false', PYTHONUTF8: '1' };
env.N8N_USE_WORKFLOW_PUBLICATION_SERVICE = 'false';
env.N8N_UNVERIFIED_PACKAGES_ENABLED = 'false';
const packet = { requirements: 'Return the sum of two numbers.', design: 'Use addition.', code: 'def add(a,b): return a - b', manual: 'Call add(2,3) to get 5.', sanitized: true, mode: 'local' };
const proof = { checks: [], realModel: MODEL, cloudTransport: 'SYNTHETIC_FIXTURES_ONLY', runtime: 'n8n 2.43.8', root };
function note(text) { proof.checks.push(text); console.log(text); }
function command(binary, args, extraEnv = {}) {
  return new Promise((resolve, reject) => {
    const child = spawn(binary, args, { env: { ...env, ...extraEnv }, windowsHide: true, cwd: root });
    let output = '';
    const collect = d => { output += d; fs.appendFileSync(path.join(root, 'setup-progress.log'), d); };
    child.stdout.on('data', collect); child.stderr.on('data', collect);
    child.on('error', reject); child.on('exit', code => resolve({ code, output }));
  });
}
let n8n;
let server;
let llmMode = 'real';
let realCount = 0;
let fixtureCount = 0;
let providerSteps = [];
async function call(route, body) {
  if (route !== 'chat') return ollama(route, body);
  if (llmMode === 'offline') throw Error('Synthetic offline fault');
  if (llmMode === 'truncated') return { done: true, done_reason: 'length', message: { content: 'Incomplete fixture' } };
  if (llmMode === 'fixture') { fixtureCount++; return { done: true, done_reason: 'stop', message: { content: 'Synthetic transport verification only; not an actual model review.' } }; }
  realCount++;
  return ollama(route, body);
}
async function providers(url, options) {
  if (url.startsWith('http://127.0.0.1:5678/')) return fetch(url, options);
  const body = JSON.parse(options.body);
  assert.ok(Object.values(options.headers).some(v => v.includes('SYNTHETIC_LOCAL_TEST_ONLY')));
  if (url.startsWith('https://generativelanguage.googleapis.com/')) {
    providerSteps.push(1); return { ok: true, json: async () => ({ candidates: [{ finishReason: 'STOP', content: { parts: [{ text: packet.design }] } }] }) };
  }
  if (url === 'https://api.openai.com/v1/chat/completions') {
    assert.ok(body.messages[0].content.includes(packet.design));
    providerSteps.push(2); return { ok: true, json: async () => ({ choices: [{ finish_reason: 'stop', message: { content: packet.code } }] }) };
  }
  if (url === 'https://api.anthropic.com/v1/messages') {
    assert.ok(body.messages[0].content.includes(packet.design)); assert.ok(body.messages[0].content.includes(packet.code));
    providerSteps.push(3); return { ok: true, json: async () => ({ stop_reason: 'end_turn', content: [{ type: 'text', text: packet.manual }] }) };
  }
  throw Error('Unexpected outbound URL blocked in verification');
}
async function main() {
  const flow = buildWorkflow();
  const credentials = ['Gemini', 'Codex', 'Claude'].map(name => ({ id: 'synthetic-' + name, name: 'SYNTHETIC ' + name, type: 'httpHeaderAuth', data: { name: 'X-Provider-Key', value: 'SYNTHETIC_LOCAL_TEST_ONLY' } }));
  for (const node of flow.nodes) {
    const credential = credentials.find(c => node.name === c.id.slice(10));
    if (credential) {
      node.parameters.authentication = 'genericCredentialType';
      node.parameters.genericAuthType = 'httpHeaderAuth';
      node.credentials = { httpHeaderAuth: { id: credential.id, name: credential.name } };
    }
  }
  const credentialFile = path.join(root, 'synthetic-credentials.json');
  const flowFile = path.join(root, 'workflow.json');
  fs.writeFileSync(credentialFile, JSON.stringify(credentials)); fs.writeFileSync(flowFile, JSON.stringify(flow));
  for (const args of [['import:credentials', '--input=' + credentialFile], ['import:workflow', '--input=' + flowFile], ['publish:workflow', '--id=' + flow.id]]) {
    console.log('Preparing isolated n8n: ' + args[0]);
    const result = await command(process.execPath, [cli, ...args]);
    fs.appendFileSync(path.join(root, 'setup.log'), result.output);
    assert.equal(result.code, 0, result.output.slice(-2000));
    if (args[0].startsWith('import')) assert.match(result.output, /Successfully imported/, result.output.slice(-1500));
  }
  note('n8n imported generated workflow and synthetic credentials into isolated database');
  server = createServer({ call, dataDir: path.join(root, 'candidates'), fetcher: providers });
  await new Promise((resolve, reject) => { server.once('error', reject); server.listen(8766, '127.0.0.1', resolve); });
  n8n = spawn(process.execPath, [cli, 'start'], { env, windowsHide: true, cwd: root });
  const log = fs.createWriteStream(path.join(root, 'n8n.log'));
  n8n.stdout.pipe(log); n8n.stderr.pipe(log);
  const webhook = 'http://127.0.0.1:5678/webhook/tri-ai-pipeline';
  async function post(url, body, token, timeout = 220000) {
    const response = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', ...(token ? { 'X-Local-Token': token } : {}) }, body: JSON.stringify(body), signal: AbortSignal.timeout(timeout) });
    const text = await response.text();
    let data; try { data = JSON.parse(text); } catch (_) { data = { raw: text }; }
    return { status: response.status, data };
  }
  let ready = false;
  const startupDeadline = Date.now() + 180000;
  while (Date.now() < startupDeadline) {
    if (n8n.exitCode !== null) throw Error('n8n exited: ' + fs.readFileSync(path.join(root, 'n8n.log'), 'utf8').slice(-2500));
    try {
      const health = await fetch('http://127.0.0.1:5678/healthz/readiness', { signal: AbortSignal.timeout(2000) });
      if (health.ok) { const ping = await post(webhook, { ping: true }, undefined, 5000); ready = ping.data.status === 'ready'; }
    } catch (_) { /* startup */ }
    if (ready) break;
    await new Promise(r => setTimeout(r, 2000));
  }
  assert.ok(ready, 'n8n webhook did not become ready: ' + fs.readFileSync(path.join(root, 'n8n.log'), 'utf8').slice(-2500));
  assert.equal(realCount, 0); note('Actual n8n Ping returned ready without model calls');
  const session = await (await fetch('http://127.0.0.1:8766/api/session')).json();
  let response = await post(webhook, packet);
  assert.notEqual(response.data.status, 'MODEL_REVIEW_ONLY'); assert.equal(realCount, 0);
  note('Actual n8n rejected request without local session token');
  response = await post('http://127.0.0.1:8766/api/n8n', { url: webhook, packet: { ...packet, confirmCandidate: true } }, session.token);
  assert.equal(response.status, 200, JSON.stringify(response)); assert.equal(response.data.status, 'MODEL_REVIEW_ONLY');
  assert.ok(response.data.step4); assert.equal(realCount, 1); assert.equal(providerSteps.length, 0);
  note('Studio proxy -> actual n8n -> local bridge -> real Ollama review -> candidate -> all 4 outputs succeeded');
  fs.writeFileSync(path.join(root, 'real-review.json'), JSON.stringify({ ...response.data, source: 'synthetic input, real local model' }, null, 2));
  llmMode = 'fixture';
  response = await post(webhook, { ...packet, confirmCandidate: true }, session.token);
  assert.equal(response.data.candidate.duplicate, true, JSON.stringify(response));
  note('Actual n8n candidate branch detected duplicate without adding a row');
  providerSteps = [];
  response = await post(webhook, { ...packet, mode: 'cloud', cloudApproved: true, models: { gemini: 'fixture', codex: 'fixture', claude: 'fixture' } }, session.token);
  assert.equal(response.data.status, 'MODEL_REVIEW_ONLY', JSON.stringify(response)); assert.deepEqual(providerSteps, [1, 2, 3]);
  note('Actual n8n cloud branch forwarded complete artifacts through all 3 synthetic providers and local review');
  providerSteps = [];
  response = await post(webhook, { ...packet, mode: 'cloud', cloudApproved: false }, session.token);
  assert.notEqual(response.data.status, 'MODEL_REVIEW_ONLY'); assert.equal(providerSteps.length, 0);
  for (const mode of ['offline', 'truncated']) {
    llmMode = mode; response = await post(webhook, { ...packet, confirmCandidate: true }, session.token);
    assert.notEqual(response.data.status, 'MODEL_REVIEW_ONLY', JSON.stringify(response));
  }
  note('Actual n8n blocked missing cloud approval and propagated offline/truncated Ollama failures');
  llmMode = 'fixture';
  const input = path.join(root, 'packet.json'); fs.writeFileSync(input, JSON.stringify(packet));
  const runner = path.join(__dirname, 'multi_ai_runner.py');
  const out = path.join(root, 'python');
  let run = await command(python, [runner, '--input', input, '--sanitized', '--save-candidate', '--output-dir', out]);
  assert.equal(run.code, 0, run.output);
  providerSteps = [];
  run = await command(python, [runner, '--input', input, '--sanitized', '--cloud', '--output-dir', out], { GEMINI_API_KEY: 'SYNTHETIC_LOCAL_TEST_ONLY', OPENAI_API_KEY: 'SYNTHETIC_LOCAL_TEST_ONLY', ANTHROPIC_API_KEY: 'SYNTHETIC_LOCAL_TEST_ONLY', GEMINI_MODEL: 'fixture', OPENAI_MODEL: 'fixture', ANTHROPIC_MODEL: 'fixture' });
  assert.equal(run.code, 0, run.output); assert.deepEqual(providerSteps, [1, 2, 3]);
  llmMode = 'offline'; run = await command(python, [runner, '--input', input, '--sanitized', '--output-dir', out]); assert.notEqual(run.code, 0);
  note('Unmodified exported Python ran against fixed localhost endpoint; local/cloud-fixture paths succeeded and offline path exited nonzero');
  const rows = fs.readFileSync(path.join(root, 'candidates/candidates.jsonl'), 'utf8').trim().split('\n').map(JSON.parse);
  assert.equal(rows.length, 1); assert.equal(rows[0].metadata.training_approved, false);
  proof.realOllamaCalls = realCount; proof.fixtureOllamaCalls = fixtureCount; proof.candidateRows = rows.length;
  fs.writeFileSync(path.join(root, 'evidence.json'), JSON.stringify(proof, null, 2));
  console.log('EVIDENCE=' + path.join(root, 'evidence.json'));
}
main().catch(error => { console.error(error.stack); process.exitCode = 1; }).finally(async () => {
  if (n8n && n8n.exitCode === null) { n8n.kill('SIGTERM'); }
  if (server) await new Promise(resolve => server.close(resolve));
});
