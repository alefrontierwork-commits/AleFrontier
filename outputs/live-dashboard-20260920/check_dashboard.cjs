const { chromium } = require('C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'); const path=require('path');
const assert=require('assert/strict');
(async()=>{
 fs.mkdirSync(path.join(__dirname,'qa'),{recursive:true});
 const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'});
 const page=await browser.newPage({viewport:{width:1500,height:1100},deviceScaleFactor:1});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8778/');
 await page.waitForFunction(()=>document.querySelectorAll('.team-card').length===6);
 await page.waitForFunction(()=>document.querySelector('#connection').textContent==='실시간 연결');
 const actual=await page.request.get('http://127.0.0.1:8778/api/status').then(r=>r.json());
 assert.equal(actual.ledger.status,'ok');
 await page.screenshot({path:path.join(__dirname,'qa','dashboard-desktop.png'),fullPage:true});
 const now=Date.now()/1000;
 let phase=0, offline=false, requests=0;
 const synthetic={observed:now,teams:actual.teams,poll_ms:2000,
  live:{status:'ok',limited:false,runs:[
   {id:'qa-live',team:'development',title:'브라우저 테스트용 실행',state:'RUNNING',started:now-5,heartbeat:now,finished:null,exit_code:null},
   {id:'qa-failed',team:'research',title:'실패 상태 확인',state:'FAILED',started:now-20,heartbeat:now-10,finished:now-10,exit_code:7},
   {id:'qa-xss',team:'marketing',title:'<img src=x onerror=alert(1)>',state:'SUCCEEDED',started:now-30,heartbeat:now-20,finished:now-20,exit_code:0}]},
  ledger:{status:'ok',last_event:now,steps:[
   {ref:'b1',run_ref:'blog-one',workflow:'blog',team:'marketing',kind:'build',state:'RUNNING',external:false},
   {ref:'b2',run_ref:'blog-one',workflow:'blog',team:'quality',kind:'verify',state:'PENDING',external:false},
   {ref:'p1',run_ref:'product-one',workflow:'product',team:'development',kind:'build',state:'FAILED',external:false}]},
  events:{status:'ok',items:[{at:now,kind:'MODIFIED',task:'UI 검증',summary:'테스트 중에만 사용하는 응답'}]}};
 await page.route('**/api/status',async route=>{
  requests++;
  if(offline)return route.abort();
  const payload=structuredClone(synthetic);payload.observed=Date.now()/1000;
  if(phase===1){payload.live.runs[0].state='SUCCEEDED';payload.live.runs[0].exit_code=0;payload.live.runs[0].finished=Date.now()/1000;}
  if(phase===2){payload.ledger={status:'invalid',last_event:null,steps:[]};payload.live={status:'invalid',runs:[],limited:false};}
  await route.fulfill({json:payload});
 });
 await page.locator('#refresh').click();
 await page.waitForFunction(()=>document.querySelector('#metric-running').textContent==='1');
 assert.equal(await page.locator('#live-runs img').count(),0);
 await page.locator('[data-live-id="qa-live"]').click();
 assert.match(await page.locator('#detail').innerText(),/브라우저 테스트용 실행/);
 await page.locator('[data-team="research"]').click();
 assert.equal(await page.locator('#live-runs .run-row').count(),1);
 await page.locator('#clear-team').click();
 await page.locator('[data-view="blog"]').click();
 assert.equal(await page.locator('#ledger-runs .run-row').count(),1);
 assert.match(await page.locator('#source-notice').innerText(),/실제 발행은 별개/);
 await page.locator('[data-view="attention"]').click();
 assert.equal(await page.locator('#live-runs .run-row').count(),1);
 await page.locator('[data-view="all"]').click();
 phase=1;
 await page.waitForFunction(()=>document.querySelector('#metric-running').textContent==='0',{},{timeout:6000});
 assert.equal(await page.locator('#metric-success').innerText(),'2');
 await page.locator('#search').fill('blog-one');
 assert.equal(await page.locator('#ledger-runs .run-row').count(),1);
 await page.locator('#search').fill('');
 await page.locator('#auto').uncheck();
 await page.waitForTimeout(300);
 const before=requests;await page.waitForTimeout(2300);assert.equal(requests,before);
 assert.match(await page.locator('#connection').innerText(),/일시정지/);
 await page.locator('#auto').check();
 offline=true;
 await page.locator('#refresh').click();
 await page.waitForFunction(()=>document.querySelector('#connection').textContent==='연결 끊김');
 assert.match(await page.locator('#error').innerText(),/마지막 수신 기록/);
 offline=false;phase=2;
 await page.locator('#refresh').click();
 await page.waitForFunction(()=>document.querySelector('#metric-tasks').textContent==='—');
 assert.match(await page.locator('#source-notice').innerText(),/읽기 오류/);
 await page.unroute('**/api/status');await page.locator('#refresh').click();
 await page.waitForFunction(()=>document.querySelector('#metric-tasks').textContent!=='—');
 await page.locator('[data-view="activity"]').click();
 assert(await page.locator('#events .event').count()>0);
 await page.locator('[data-view="all"]').click();
 await page.setViewportSize({width:390,height:844});
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 await page.screenshot({path:path.join(__dirname,'qa','dashboard-mobile.png'),fullPage:true});
 await page.setViewportSize({width:1500,height:1100});
 if(await page.locator('#live-runs .run-row').count())await page.locator('#live-runs .run-row').first().click();
 await page.screenshot({path:path.join(__dirname,'qa','dashboard-desktop.png'),fullPage:true});
 assert.deepEqual(errors,[]);
 const report={result:'PASS',checks:['actual sources','six teams','task detail','team filter','blog filter','attention filter','automatic state update','search','pause','disconnect and recovery','corrupt source','activity view','mobile overflow','HTML injection','browser errors'],sourceSteps:actual.ledger.steps.length,liveRuns:actual.live.runs.length};
 fs.writeFileSync(path.join(__dirname,'qa','report.json'),JSON.stringify(report,null,2));
 console.log(JSON.stringify(report));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
