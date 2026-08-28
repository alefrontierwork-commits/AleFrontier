import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import vm from 'node:vm';

const scriptPath = path.join(path.dirname(fileURLToPath(import.meta.url)), 'cleaning_script.gs');
const source = readFileSync(scriptPath, 'utf8');
const sandbox = {
  Utilities: {
    formatDate(date) {
      const year = date.getFullYear();
      const month = String(date.getMonth() + 1).padStart(2, '0');
      const day = String(date.getDate()).padStart(2, '0');
      return `${year}-${month}-${day}`;
    },
  },
  Session: { getScriptTimeZone: () => 'UTC' },
};
vm.createContext(sandbox);
vm.runInContext(source, sandbox, { filename: scriptPath });

let input = '';
process.stdin.setEncoding('utf8');
for await (const chunk of process.stdin) input += chunk;
const cases = JSON.parse(input);
const results = cases.map(({ raw, convention }) => sandbox.normalizeDateDetailed(raw, convention));
process.stdout.write(JSON.stringify(results));
