const fs = require('node:fs');
const path = require('node:path');
const { buildWorkflow } = require('./pipeline.js');
const root = __dirname;
let html = fs.readFileSync(path.join(root, 'studio.html'), 'utf8');
for (const name of ['studio.css', 'studio-extra.css']) {
  html = html.replace('<link rel="stylesheet" href="/' + name + '">', () => '<style>' + fs.readFileSync(path.join(root, name), 'utf8') + '</style>');
}
for (const name of ['pipeline.js', 'studio-ui.js', 'studio.js']) {
  // Prevent script-end sequences in export literals from ending the HTML script element.
  const source = fs.readFileSync(path.join(root, name), 'utf8').replace(/<\/script/gi, '<\\/script');
  const python = name === 'studio.js' ? 'window.STUDIO_PYTHON_SOURCE = ' + JSON.stringify(fs.readFileSync(path.join(root, 'multi_ai_runner.py'), 'utf8')).replace(/</g, '\\u003c') + ';\n' : '';
  html = html.replace('<script defer src="/' + name + '"></script>', () => '<script>' + python + source + '</script>');
}
fs.writeFileSync(path.join(root, 'tri_ai_pipeline_studio_gemini_codex_claude.html'), html);
fs.writeFileSync(path.join(root, 'tri_ai_n8n_workflow.json'), JSON.stringify(buildWorkflow(), null, 2));
console.log('Built standalone HTML and n8n workflow from reviewed sources.');
