const fs = require('node:fs');
const path = require('node:path');
const {run, childEnvironment} = require('./subscription.cjs');
(async () => {
  const env = childEnvironment(), cwd = path.join(__dirname, 'verification/model-selection');
  fs.mkdirSync(cwd, {recursive:true});
  const codex = path.join(env.APPDATA, 'npm/node_modules/@openai/codex/bin/codex.js');
  const claude = path.join(env.USERPROFILE, '.local/bin/claude.exe');
  const results = await Promise.all([
    run(process.execPath, [codex, 'exec', '--model', 'gpt-5.6-terra', '--ignore-user-config', '--sandbox', 'read-only', '--skip-git-repo-check', '--ephemeral', '--json', '-C', cwd, '-'], {cwd, env, input:'Do not use any tools. Reply only MODEL_OK.', timeout:120000}),
    run(claude, ['--model','claude-sonnet-5-5','--safe-mode','--restricted','--strict-mcp-config','--no-session-persistence','--tools','','--output-format','json','-p'], {cwd, env, input:'Reply only MODEL_OK.', timeout:120000})
  ]);
  for (let i=0;i<results.length;i++) {
    const r=results[i];
    const rows=r.stdout.trim().split('\n').filter(Boolean).map(x=>{try{return JSON.parse(x)}catch{return {text:x}}});
    const record={requestedModel:i?'claude-sonnet-5-5':'gpt-5.6-terra',exitCode:r.code,events:rows.filter(x=>['result','turn.completed','turn.failed','error','system'].includes(x.type)),stderr:r.stderr};
    fs.writeFileSync(path.join(cwd, (i?'claude':'codex')+'.json'), JSON.stringify(record,null,2));
    console.log(JSON.stringify(record));
  }
  if(results.some(r=>r.code!==0)) process.exitCode=1;
})();
