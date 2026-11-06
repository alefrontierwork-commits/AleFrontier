const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { childEnvironment, parseClaude, createSubscription } = require('./subscription.cjs');
function claudeOutput(ok = true) {
  return [
    { type: 'assistant', message: { content: [{ type: 'tool_use', id: 'test', name: 'Bash', input: { command: 'python -m unittest -v' } }] } },
    { type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 'test', is_error: !ok, content: ok ? 'Ran 3 tests in 0.1s\nOK' : 'FAILED' }] } },
    { type: 'result', subtype: 'success', result: 'Synthetic review; no certification.', is_error: false }
  ].map(JSON.stringify).join('\n');
}
test('subscription child environment removes API auth and endpoint overrides, not parent settings', () => {
  const original = { ANTHROPIC_API_KEY: 'x', ANTHROPIC_AUTH_TOKEN: 'x', OPENAI_BASE_URL: 'https://example.test', CODEX_API_KEY: 'x', CLAUDE_API_KEY: 'x', CLAUDE_CODE_USE_BEDROCK: '1', CLAUDE_CODE_OAUTH_TOKEN: 'x', CLAUDECODE: '1', USERPROFILE: 'keep' };
  const env = childEnvironment(original);
  assert.equal(env.USERPROFILE, 'keep');
  for (const key of Object.keys(original).filter(k => k !== 'USERPROFILE')) assert.equal(env[key], undefined);
  assert.equal(original.ANTHROPIC_API_KEY, 'x');
});
test('Claude success requires actual unittest tool result, not a model claim', () => {
  assert.ok(parseClaude({ code: 0, stdout: claudeOutput() }).review);
  assert.throws(() => parseClaude({ code: 0, stdout: claudeOutput(false) }));
  assert.throws(() => parseClaude({ code: 0, stdout: JSON.stringify({ type: 'result', subtype: 'success', result: 'All tests passed', is_error: false }) }));
  assert.throws(() => parseClaude({ code: 1, stdout: claudeOutput() }));
});
test('subscription orchestration checks consent/auth, preserves artifacts and fails closed', async t => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'subscription-test-'));
  t.after(() => fs.rmSync(root, { recursive: true, force: true }));
  let mode = 'ok', calls = 0;
  const invoke = async (binary, args, opts) => {
    calls++;
    assert.equal(opts.env.ANTHROPIC_API_KEY, undefined);
    if (args.includes('login')) return { code: 0, stdout: 'Logged in using ChatGPT', stderr: '' };
    if (args.includes('auth')) return { code: 0, stdout: JSON.stringify({ loggedIn: true, authMethod: 'claude.ai', subscriptionType: 'pro', ...(mode === 'api' ? { apiKeySource: 'apiKeyHelper' } : {}) }) };
    if (args.includes('exec')) {
      assert.equal(args[args.indexOf('--model') + 1], 'gpt-5.6-terra');
      assert.ok(args.includes('workspace-write')); assert.ok(args.includes('--ignore-user-config')); assert.ok(!args.some(v => v.includes('bypass')));
      for (const [name, text] of Object.entries({ 'implementation.py': 'def add(a,b): return a+b', 'test_implementation.py': 'synthetic test', 'design.md': 'Add two numbers.', 'manual.md': 'Call add(2,3).' })) fs.writeFileSync(path.join(opts.cwd, name), text);
      const result = [{ type: 'turn.completed' }, { type: 'item.completed', item: { type: 'command_execution', command: 'python -m unittest -v', exit_code: mode === 'bad-test' ? 1 : 0, aggregated_output: 'Ran 3 tests\nOK' } }];
      return { code: 0, stdout: result.map(JSON.stringify).join('\n') };
    }
    assert.equal(args[args.indexOf('--model') + 1], 'claude-sonnet-5-5');
    assert.ok(args.includes('--safe-mode')); assert.ok(args.includes('--restricted')); assert.ok(args.includes('dontAsk'));
    return { code: 0, stdout: claudeOutput() };
  };
  const service = createSubscription({ root, checkText: text => { if (text.includes('secret-fixture')) throw Error('secret rejected'); }, invoke });
  const body = { requirements: 'Add numbers', sanitized: true, cloudApproved: true, executionApproved: true };
  assert.throws(() => service.start({ ...body, executionApproved: false })); assert.equal(calls, 0);
  assert.throws(() => service.start({ ...body, requirements: 'secret-fixture' }));
  async function finish(id) { let job; do { await new Promise(r => setTimeout(r, 5)); job = service.status(id); } while (job.state === 'running'); return job; }
  const first = service.start(body); assert.throws(() => service.start(body));
  let job = await finish(first.id); assert.equal(job.state, 'done', job.error); assert.ok(job.packet.manual.includes('Claude final review'));
  assert.ok(fs.existsSync(path.join(job.directory, 'verification.json'))); assert.equal(fs.existsSync(path.join(root, 'candidates.jsonl')), false);
  mode = 'api'; job = await finish(service.start(body).id); assert.equal(job.state, 'failed'); assert.match(job.error, /subscription login required/);
  mode = 'bad-test'; job = await finish(service.start(body).id); assert.equal(job.state, 'failed'); assert.match(job.error, /execution evidence/);
});
