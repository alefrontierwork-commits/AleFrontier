import fs from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
const root='C:/AleFrontier/outputs/mintrocket_portfolio_20260905/review';
const {FileBlob,PresentationFile}=await import(pathToFileURL('C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs').href);
const p=await PresentationFile.importPptx(await FileBlob.load(root+'/canva-downloaded.pptx'));
await fs.mkdir(root+'/render',{recursive:true});
for(let i=0;i<p.slides.items.length;i++){
 const blob=await p.export({slide:p.slides.items[i],format:'png',scale:1});
 await fs.writeFile(root+'/render/slide-'+String(i+1).padStart(2,'0')+'.png',new Uint8Array(await blob.arrayBuffer()));
 console.log('Rendered downloaded slide',i+1);
}
