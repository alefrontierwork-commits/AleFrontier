import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import path from 'node:path';
import {test} from 'node:test';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';
const root=path.resolve(process.env.ALEFRONTIER_PRODUCTS || 'products','03-ecommerce-dashboard');
const cases=JSON.parse(execFileSync(process.env.ALE_QA_PYTHON || 'python',[path.join(root,'qa/reference_orders.py')],{encoding:'utf8'}));
const numberDate=value=>{
 if(typeof value!=='string'||!/^\d{4}-\d{2}-\d{2}(T.*)?$/.test(value)) return value;
 const d=new Date(value.endsWith('Z')?value:value+'Z');
 if(!Number.isFinite(+d)||d.toISOString().slice(0,10)!==value.slice(0,10)) return value;
 return (+d-Date.UTC(1899,11,30))/86400000;
};
for(const c of cases) test(c.name,async()=>{
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(root,'ecommerce_order_inventory_dashboard.xlsx')));
 const o=w.worksheets.getItem('Orders'),d=w.worksheets.getItem('Dashboard'),m=w.worksheets.getItem('Monthly Summary');
 const v=(s,a)=>s.getRange(a).values[0][0];
 o.getRange('A7:H1007').clear({applyTo:'contents'});
 o.getRange(`A7:H${6+c.rows.length}`).values=c.rows.map(r=>r.map((x,i)=>x===''?null:i===1?numberDate(x):x));
 if(c.overflow){assert.match(String(v(d,'A8')),/BLOCK.*capacity/i); for(const cell of ['A6','C6','E6']) assert.equal(String(v(d,cell)),'#N/A');return;}
 ['A6','C6','E6'].forEach((cell,i)=>assert.ok(Math.abs(Number(v(d,cell))-c.totals[i])<1e-8,`${cell}: ${v(d,cell)} != ${c.totals[i]}`));
 const flags=o.getRange(`K7:K${Math.max(7,6+c.rows.length)}`).values.flat().map((x,i)=>x?i+7:null).filter(x=>x!==null);
 assert.deepEqual(flags,c.errors);
 for(const [month,expected] of Object.entries(c.monthly)){
   m.getRange('B4').values=[[numberDate(month+'-01')]];
   ['B18','C18','D18'].forEach((cell,i)=>assert.ok(Math.abs(Number(v(m,cell))-expected[i])<1e-8,`${month} ${cell}: ${v(m,cell)} != ${expected[i]}`));
 }
 // Replacing input twice must not accumulate stale sales or order counts.
 o.getRange('A7:H1007').clear({applyTo:'contents'});
 assert.equal(v(d,'A6'),0);assert.equal(v(d,'C6'),0);
});
