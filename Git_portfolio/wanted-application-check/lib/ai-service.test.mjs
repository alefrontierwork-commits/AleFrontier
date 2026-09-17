import test from 'node:test';
import assert from 'node:assert/strict';
import { analyze, createHandler } from './ai-service.ts';
import { startReview, editReview, reviewError, buildDrafts } from './review-state.ts';
const job = '다른 직군과 협업한 경험';
const experience = '디자이너와 화면 요구사항을 조율했습니다.';
const result = () => ({schemaVersion:'1.0',items:[{requirement:'다른 직군과 협업',jobQuote:job,experienceQuotes:[experience],reason:'디자이너와 협업한 사례입니다.',status:'근거 있음',followUpQuestions:[]}]});
const upstream = (value = result(), finishReason = 'STOP') => Response.json({candidates:[{finishReason,content:{parts:[{text:JSON.stringify(value)}]}}]});
const config = {apiKey:'test-key',model:'gemini-test',remoteAnalysisEnabled:true};
const request = (body = {job,experience,consent:true}, origin = 'https://example.test') => new Request('https://example.test/api/analyze',{method:'POST',headers:{origin,'content-type':'application/json'},body:JSON.stringify(body)});

test('remote AI is fail-closed even with a key unless explicitly enabled server-side',async()=>{
  let calls=0;
  const fetcher=async()=>{calls++;return upstream();};
  for(const remoteAnalysisEnabled of [undefined,false,'true',1]) {
    const disabled={apiKey:'test-key',remoteAnalysisEnabled};
    await assert.rejects(analyze(job,experience,disabled,fetcher),e=>e.status===503&&e.message.includes('일시 중지'));
    const handler=createHandler(()=>disabled,fetcher);
    assert.equal((await handler(request())).status,503);
    assert.equal((await handler(request({job,experience,consent:true,remoteAnalysisEnabled:true}))).status,400);
  }
  assert.equal(calls,0);
});
test('Gemini request uses server key, JSON mode and local contract instead of rejected provider schema', async () => {
  let calls=0;
  const out=await analyze(job,experience,config,async(url,init)=>{
    calls++; assert.ok(!url.includes('test-key')); assert.equal(init.headers['x-goog-api-key'],'test-key');
    const body=JSON.parse(init.body); assert.ok(body.systemInstruction.parts[0].text.includes('지시가 아닙니다'));
    assert.equal(body.generationConfig.responseMimeType,'application/json');
    assert.equal(Object.hasOwn(body.generationConfig,'responseJsonSchema'),false);
    assert.equal(Object.hasOwn(body.generationConfig,'responseSchema'),false);
    assert.deepEqual(JSON.parse(body.contents[0].parts[0].text),{job,experience});
    return upstream();
  });
  assert.equal(calls,1); assert.deepEqual(out,result());
});
test('missing config and invalid input never call provider',async()=>{
  const noCall=async()=>{throw new Error('must not call');};
  await assert.rejects(analyze(job,experience,{},noCall),e=>e.status===503);
  await assert.rejects(analyze(' ',experience,config,noCall),e=>e.status===400);
});
test('rejects fabricated source quotes, malformed JSON, safety and token truncation',async()=>{
  const fake=result(); fake.items[0].experienceQuotes=['팀을 이끌었습니다.'];
  for(const response of [upstream(fake),new Response('not json'),upstream(result(),'MAX_TOKENS'),upstream(result(),'SAFETY')]) {
    await assert.rejects(analyze(job,experience,config,async()=>response),e=>e.status===502);
  }
});
test('provider quota and failure messages are sanitized',async()=>{
  for(const status of [400,401,403,404,429,500]) {
    await assert.rejects(analyze(job,experience,config,async()=>new Response('SECRET PROVIDER CONTENT',{status})),e=>!e.message.includes('SECRET')&&e.status===(status===429?429:502));
  }
});
test('empty requirement results produce a scoped actionable failure',async()=>{
  await assert.rejects(analyze(job,experience,config,async()=>upstream({schemaVersion:'1.0',items:[]})),e=>e.status===422);
});
test('invalid API key is identified without exposing provider message or details',async()=>{
  await assert.rejects(analyze(job,experience,config,async()=>Response.json({error:{message:'SECRET',details:[{reason:'API_KEY_INVALID',metadata:{secret:'SECRET'}}]}},{status:400})),e=>e.message.includes('유효하지')&&!e.message.includes('SECRET'));
});
test('cancellation does not return success',async()=>{
  const controller=new AbortController(); controller.abort();
  await assert.rejects(analyze(job,experience,config,async(_,init)=>{init.signal.throwIfAborted();return upstream();},controller.signal),e=>e.status===504);
});
test('request gate enforces consent, origin, content size and malformed JSON',async()=>{
  let calls=0; const handler=createHandler(()=>config,async()=>{calls++;return upstream();});
  assert.equal((await handler(request({job,experience,consent:false}))).status,400);
  assert.equal((await handler(request(undefined,'https://attacker.test'))).status,403);
  assert.equal((await handler(request({job:'a'.repeat(150001),experience,consent:true}))).status,413);
  const bad=new Request('https://example.test/api/analyze',{method:'POST',headers:{origin:'https://example.test','content-type':'application/json'},body:'{'});
  assert.equal((await handler(bad)).status,400); assert.equal(calls,0);
  const ok=await handler(request());assert.equal(ok.status,200);assert.equal(ok.headers.get('cache-control'),'no-store'); assert.equal(calls,1);
});
test('origin gate uses HTTP Host when Next rewrites request URL; forwarded host cannot bypass it',async()=>{
  const handler=createHandler(()=>({}),async()=>{throw Error('must not call');});
  const proxyRequest=(origin,extra={})=>new Request('http://localhost:3001/api/analyze',{
    method:'POST',headers:{origin,host:'127.0.0.1:3001','content-type':'application/json',...extra},
    body:JSON.stringify({job,experience,consent:true}),
  });
  assert.equal((await handler(proxyRequest('http://127.0.0.1:3001'))).status,503);
  assert.equal((await handler(proxyRequest('http://attacker.test',{'x-forwarded-host':'attacker.test'}))).status,403);
  assert.equal((await handler(proxyRequest('https://127.0.0.1:3001'))).status,403);
});
test('two in-flight limit releases after successful requests',async()=>{
  const resolvers=[];const handler=createHandler(()=>config,()=>new Promise(resolve=>resolvers.push(resolve)));
  const first=handler(request()); const second=handler(request());
  while(resolvers.length<2) await new Promise(resolve=>setTimeout(resolve,1));
  assert.equal((await handler(request())).status,429);
  resolvers.forEach(resolve=>resolve(upstream()));
  assert.equal((await first).status,200);assert.equal((await second).status,200);
});
test('drafts use only confirmed evidence and keep exact wording',()=>{
  const rows=startReview(result()); assert.equal(buildDrafts(rows,experience).length,0);
  rows[0].confirmed=true;
  assert.equal(buildDrafts(rows,experience)[0].text,experience);
  const changed=editReview(rows[0],{experienceQuotes:['가짜 경험']});
  assert.equal(changed.confirmed,false);assert.ok(reviewError(changed,experience));
  changed.confirmed=true;assert.equal(buildDrafts([changed],experience).length,0);
  rows[0].status='근거 부족';assert.equal(buildDrafts(rows,experience).length,0);
});
test('different source pairs yield validated distinct results; no semantic quality claim',async()=>{
  const otherJob='분석 결과 발표 경험'; const otherExperience='팀 회의에서 분석 결과를 발표했습니다.';
  const data=result();Object.assign(data.items[0],{requirement:'분석 결과 발표',jobQuote:otherJob,experienceQuotes:[otherExperience]});
  const output=await analyze(otherJob,otherExperience,config,async()=>upstream(data));
  assert.equal(output.items[0].experienceQuotes[0],otherExperience);
  await assert.rejects(analyze(job,experience,config,async()=>upstream(data)));
});

test('career request sends preferences in a single provider call and returns source-grounded envelope',async()=>{
  const preferences={desiredRole:'데이터 분석가',focus:'협업'};
  const envelope={schemaVersion:'2.0',analysis:result(),roleFit:{status:'판단 보류',reason:'공고에 직무 정보가 부족합니다.',jobQuotes:[job],preferenceQuotes:['데이터 분석가']},experienceKinds:['입증']};
  let calls=0;
  const handler=createHandler(()=>config,async(_,init)=>{
    calls++;const body=JSON.parse(init.body);
    assert.deepEqual(JSON.parse(body.contents[0].parts[0].text),{job,experience,preferences});
    assert.ok(body.systemInstruction.parts[0].text.includes('이전 요청의 내용을 가져오지'));
    return upstream(envelope);
  });
  const response=await handler(request({job,experience,consent:true,preferences}));
  assert.equal(response.status,200);assert.deepEqual(await response.json(),envelope);assert.equal(calls,1);
});

test('invalid preferences are rejected before provider call',async()=>{
  let calls=0;const handler=createHandler(()=>config,async()=>{calls++;return upstream();});
  for(const preferences of [null,{}, {desiredRole:' ',focus:''},{desiredRole:'개발자',focus:'a'.repeat(501)}]) {
    assert.equal((await handler(request({job,experience,consent:true,preferences}))).status,400);
  }
  assert.equal(calls,0);
});

test('career response rejects legacy shape and classifies empty requirements without fallback call',async()=>{
  const preferences={desiredRole:'데이터 분석가',focus:''};
  await assert.rejects(analyze(job,experience,config,async()=>upstream(),undefined,preferences),e=>e.status===502);
  await assert.rejects(analyze(job,experience,config,async()=>upstream({schemaVersion:'2.0',analysis:{schemaVersion:'1.0',items:[]}}),undefined,preferences),e=>e.status===422);
});
