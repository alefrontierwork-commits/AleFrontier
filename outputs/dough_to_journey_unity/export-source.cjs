const fs = require('fs');
const path = require('path');
const ts = require('C:/Project_NHNGames/node_modules/typescript/lib/typescript.js');
const root = __dirname;
const cache = path.join(root, 'reference-core');
fs.mkdirSync(cache, {recursive:true});
for (const name of fs.readdirSync(path.join(root,'source-web/src/core')).filter(n=>n.endsWith('.ts'))) {
  const input=fs.readFileSync(path.join(root,'source-web/src/core',name),'utf8');
  fs.writeFileSync(path.join(cache,name.replace('.ts','.js')),ts.transpileModule(input,{compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2020}}).outputText);
}
const get=n=>require(path.join(cache,n+'.js'));
const t=get('topping'), sk=get('skill'), p=get('pizza'), d=get('dice'), f=get('forming'), portion=get('divide'), run=get('run'), battle=get('battle'), reward=get('reward');
const out=path.join(root,'Unity/Assets/Resources');
fs.mkdirSync(out,{recursive:true});
const data={toppings:t.ALL_TOPPINGS,skills:Object.values(sk.SKILLS),dice:Object.values(d.DICE),portions:portion.PORTIONS,stretches:f.STRETCHES,pizzaNames:t.TASTES.flatMap(a=>t.TASTES.map(b=>p.PIZZA_NAMES[a][b]))};
fs.writeFileSync(path.join(out,'GameData.json'),JSON.stringify(data,null,2));
function rng(seed){let s=seed>>>0;return ()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;};}
const fixtures=[];
for(let i=0;i<72;i++) {
  const random=rng(i+200); Math.random=random;
  let r=run.createRun('테스트',i%6+1,portion.PORTIONS[i%4].id,[20,70,95][i%3],f.STRETCHES[i%4].id);
  for(let k=0;k<i%8;k++) {const top=t.ALL_TOPPINGS[(i*7+k*13)%95];r=run.addTopping(r,top,t.toppingStats(top));}
  if(i%2)r=run.bake(r);
  const created=JSON.parse(JSON.stringify(r));
  const seed=i+900;
  const draw=run.drawEncounter({...r,stage:i%10+1},rng(seed));
  const offer=reward.makeOffer(r,rng(seed));
  const cardRuns=offer.cards.map(c=>reward.applyCard(r,c));
  let s=battle.startBattle(run.refillMp(draw.run),draw.enc);
  const commands=[{type:'defend'},{type:'attack'},{type:'skill',id:sk.SKILL_IDS[i%11]},{type:'item'},{type:'pass'}];
  const turns=[];
  for(let k=0;k<commands.length;k++){s=battle.takeTurn(s,commands[k],rng(seed+k));turns.push(s);}
  fixtures.push({index:i,created,enc:draw.enc,offer,cardRuns,turns,commands});
}
fs.writeFileSync(path.join(out,'ParityFixtures.json'),JSON.stringify({cases:fixtures},null,2));
console.log('Exported '+data.toppings.length+' toppings, '+data.skills.length+' skills, 72 deterministic cross-language fixtures.');
