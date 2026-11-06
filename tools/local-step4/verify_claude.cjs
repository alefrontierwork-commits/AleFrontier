const fs = require('node:fs');
const path = require('node:path');
const { run, childEnvironment, parseClaude } = require('./subscription.cjs');
const cwd = path.join(__dirname, 'verification/subscription-1792423930432/45c654ab-df3a-4cde-9818-ac45d7df55c1');
const claude = path.join(process.env.USERPROFILE, '.local/bin/claude.exe');
const command = '"C:/AleFrontier/phi-worker/.venv/Scripts/python.exe" -m unittest -v';
async function main() {
  const result = await run(claude, ['--safe-mode', '--restricted', '--strict-mcp-config', '--no-session-persistence', '--permission-mode', 'dontAsk', '--permission-prompts', 'none', '--tools', 'Read,Bash', '--allowedTools', `Read,Bash(${command})`, '--output-format', 'stream-json', '--verbose', '-p'], { cwd, env: childEnvironment(), input: `Review implementation.py, test_implementation.py, design.md, manual.md. Run exactly ${command} with Bash. Do not edit files or run other commands. Report actual test results and defects in under 2000 UTF-8 bytes. Synthetic requirement: add finite numbers, reject booleans/other types and non-finite values.` });
  console.log('EXIT=' + result.code);
  console.log(result.stderr.slice(-5000));
  fs.writeFileSync(path.join(cwd, 'claude-synthetic-diagnostic.jsonl'), result.stdout);
  const reviewed = parseClaude(result);
  console.log(JSON.stringify(reviewed));
}
main().catch(error => { console.error(error.message); process.exitCode = 1; });
