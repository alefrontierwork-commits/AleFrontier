const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const http = require('node:http');
const { createServer, validate, MODEL } = require('./server.cjs');
const sample = { sanitized: true, requirements: 'Return the sum of two numbers.', design: 'Use addition.', code: 'def add(a, b): return a - b', manual: 'Call add(2, 3) to get 5.' };
// Use HTTP directly so Host-boundary tests do not depend on fetch's forbidden-header handling.
function fetch(url, options = {}) {
  return new Promise((resolve, reject) => {
    const req = http.request(url, options, res => {
      const chunks = [];
      res.on('data', chunk => chunks.push(chunk));
      res.on('end', () => {
        const text = Buffer.concat(chunks).toString('utf8');
        resolve({ status: res.statusCode, text: async () => text, json: async () => JSON.parse(text) });
      });
    });
    req.on('error', reject);
    req.end(options.body);
  });
}

test('reject missing artifacts, secrets, personal data and oversize packets', () => {
  assert.throws(() => validate({ ...sample, sanitized: false }));
  assert.throws(() => validate({ ...sample, code: '' }));
  assert.throws(() => validate({ ...sample, code: 'sk-' + 'x'.repeat(20) }));
  assert.throws(() => validate({ ...sample, code: 'password = "synthetic-test-value"' }));
  assert.throws(() => validate({ ...sample, manual: 'example@example.com' }));
  assert.throws(() => validate({ ...sample, code: '가'.repeat(5000) }));
  assert.equal(validate(sample).code, sample.code);
});

test('loopback API rejects unsafe requests, audits complete source and persists candidates safely', async t => {
  const dataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'local-step4-'));
  let mode = 'ok';
  let chatBody;
  const call = async (route, body) => {
    if (route === 'tags') return { models: [{ name: MODEL, ...(mode === 'cloud' ? { remote_host: 'https://example.com' } : {}) }] };
    if (route === 'show') return {};
    chatBody = body;
    if (mode === 'offline') throw Error('Ollama unavailable');
    return { done: true, done_reason: mode === 'truncated' ? 'length' : 'stop', message: { content: 'Subtraction contradicts addition. Tests not executed.' } };
  };
  let server = createServer({ call, dataDir });
  async function listen() { await new Promise(resolve => server.listen(0, '127.0.0.1', resolve)); }
  await listen();
  t.after(async () => { await new Promise(resolve => server.close(resolve)); fs.rmSync(dataDir, { recursive: true, force: true }); });
  let base = 'http://127.0.0.1:' + server.address().port;
  let token = (await (await fetch(base + '/api/session', { headers: { Host: '127.0.0.1:8766' } })).json()).token;
  async function post(route, body = sample, headers = {}) {
    const response = await fetch(base + '/api/' + route, { method: 'POST', headers: { Host: '127.0.0.1:8766', 'Content-Type': 'application/json', 'X-Local-Token': token, ...headers }, body: JSON.stringify(body) });
    return { status: response.status, text: await response.text() };
  }
  await t.test('origin, host and token checks', async () => {
    assert.equal((await post('audit', sample, { Origin: 'https://example.com' })).status, 403);
    assert.equal((await post('audit', sample, { Host: 'evil.test' })).status, 403);
    assert.equal((await post('audit', sample, { 'X-Local-Token': 'wrong' })).status, 403);
  });
  await t.test('fail closed on offline, cloud and truncated response', async () => {
    for (mode of ['offline', 'cloud', 'truncated']) {
      assert.equal((await post('audit')).status, 400);
      assert.equal((await post('candidate', { ...sample, confirmCandidate: true })).status, 400);
    }
    assert.equal(fs.existsSync(path.join(dataDir, 'candidates.jsonl')), false);
    mode = 'ok';
  });
  let id;
  await t.test('all source text reaches model; no automatic candidate write', async () => {
    const result = await post('audit');
    assert.equal(result.status, 200);
    id = JSON.parse(result.text).id;
    assert.deepEqual(JSON.parse(chatBody.messages[1].content), validate(sample));
    assert.equal(fs.existsSync(path.join(dataDir, 'candidates.jsonl')), false);
  });
  await t.test('confirmation and unchanged audit required; dedup and distinct append', async () => {
    assert.equal((await post('candidate', { ...sample, id })).status, 400);
    assert.equal((await post('candidate', { ...sample, code: 'changed', id, confirmCandidate: true })).status, 400);
    assert.equal(JSON.parse((await post('candidate', { ...sample, id, confirmCandidate: true })).text).count, 1);
    assert.equal(JSON.parse((await post('candidate', { ...sample, id, confirmCandidate: true })).text).duplicate, true);
    const next = { ...sample, code: 'def add(a, b): return a + b' };
    const nextId = JSON.parse((await post('audit', next)).text).id;
    await post('candidate', { ...next, id: nextId, confirmCandidate: true });
    const rows = fs.readFileSync(path.join(dataDir, 'candidates.jsonl'), 'utf8').trim().split('\n').map(JSON.parse);
    assert.equal(rows.length, 2);
    assert.equal(rows[0].metadata.id, id);
    assert.equal(rows[0].metadata.training_approved, false);
  });
  await t.test('restart preserves export and dedup; Modelfile contains no artifact data', async () => {
    await new Promise(resolve => server.close(resolve));
    server = createServer({ call, dataDir }); await listen();
    base = 'http://127.0.0.1:' + server.address().port;
    token = (await (await fetch(base + '/api/session', { headers: { Host: '127.0.0.1:8766' } })).json()).token;
    assert.equal((await post('export')).text.trim().split('\n').length, 2);
    await post('audit');
    assert.equal(JSON.parse((await post('candidate', { ...sample, id, confirmCandidate: true })).text).duplicate, true);
    const mf = (await post('modelfile')).text;
    assert.ok(mf.startsWith('# Prompt configuration only.'));
    assert.ok(!mf.includes(sample.code));
  });
});
