const fs = require('node:fs');
const path = require('node:path');
const { createSubscription, run } = require('./subscription.cjs');
const root = path.join(__dirname, 'verification', 'subscription-' + Date.now());
const service = createSubscription({ root, checkText: text => { if (Buffer.byteLength(text) > 12000) throw Error('Packet too large'); }, invoke: async (binary, args, options) => {
  const result = await run(binary, args, options);
  if (args.includes('exec')) {
    const events = result.stdout.trim().split('\n').filter(Boolean).map(line => JSON.parse(line));
    const diagnostic = events.filter(e => e.type === 'error' || e.type === 'turn.failed' || (e.type === 'item.completed' && ['command_execution', 'agent_message'].includes(e.item?.type)));
    fs.writeFileSync(path.join(root, 'codex-diagnostic.json'), JSON.stringify(diagnostic, null, 2));
    console.log('Codex diagnostic: ' + path.join(root, 'codex-diagnostic.json'));
  }
  return result;
} });
const job = service.start({ requirements: 'Synthetic smoke test. Implement add_numbers(a,b) for finite int/float inputs excluding booleans. Return their sum. Raise TypeError for other types and ValueError for non-finite numbers. Standard library only; no files, network, GUI or package installation. Provide a short English manual and meaningful unittest cases.', sanitized: true, cloudApproved: true, executionApproved: true });
console.log('JOB=' + job.id);
let last;
const timer = setInterval(() => {
  const state = service.status(job.id);
  if (state.stage !== last) { console.log(state.stage); last = state.stage; }
  if (state.state !== 'running') {
    clearInterval(timer);
    fs.writeFileSync(path.join(root, 'evidence.json'), JSON.stringify(state, null, 2));
    console.log('EVIDENCE=' + path.join(root, 'evidence.json'));
    if (state.state !== 'done') { console.error(state.error); process.exitCode = 1; }
    else console.log('Native subscription CLI smoke passed; no automatic candidate storage.');
  }
}, 1000);
