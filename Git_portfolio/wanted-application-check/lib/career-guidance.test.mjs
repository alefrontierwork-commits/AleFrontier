import test from 'node:test';
import assert from 'node:assert/strict';
import { parsePreferences, parseCareerAnalysis, preparationSteps } from './career-guidance.ts';
const job='데이터 분석가 모집. SQL 분석 경험. 디자이너 협업 경험.';
const experience='SQL로 데이터를 분석했습니다. 디자이너 협업 경험은 없습니다.';
const preferences={desiredRole:'데이터 분석가',focus:''};
const fixture=()=>({schemaVersion:'2.0',roleFit:{status:'부합',reason:'직무명이 일치합니다.',jobQuotes:['데이터 분석가'],preferenceQuotes:['데이터 분석가']},experienceKinds:['입증','경험 없음'],analysis:{schemaVersion:'1.0',items:[
  {requirement:'SQL 분석',jobQuote:'SQL 분석 경험',experienceQuotes:['SQL로 데이터를 분석했습니다.'],reason:'SQL 경험 명시',status:'근거 있음',followUpQuestions:[]},
  {requirement:'디자이너 협업',jobQuote:'디자이너 협업 경험',experienceQuotes:['디자이너 협업 경험은 없습니다.'],reason:'경험이 없다고 명시',status:'확인 필요',followUpQuestions:['협업 성과를 설명하세요.']},
]}});
test('requires a bounded desired role, permits empty focus and custom roles',()=>{
  assert.deepEqual(parsePreferences(preferences),preferences);
  assert.equal(parsePreferences({desiredRole:' QA 엔지니어 ',focus:'테스트'}).desiredRole,'QA 엔지니어');
  for(const p of [{desiredRole:' ',focus:''},{desiredRole:'a'.repeat(101),focus:''},{desiredRole:'분석',focus:'a'.repeat(501)}]) assert.throws(()=>parsePreferences(p));
});
test('role fit requires both real job and preference quotes; no score field',()=>{
  assert.equal(parseCareerAnalysis(fixture(),job,experience,preferences).roleFit.status,'부합');
  for(const mutate of [v=>v.roleFit.jobQuotes=['없는 공고'],v=>v.roleFit.preferenceQuotes=['데이터 엔지니어'],v=>v.roleFit.jobQuotes=[],v=>v.roleFit.score=90]){const v=fixture();mutate(v);assert.throws(()=>parseCareerAnalysis(v,job,experience,preferences));}
});
test('no-role-information allows judgment withheld without job quote',()=>{
  const v=fixture();v.roleFit={status:'판단 보류',reason:'직무 정보가 부족합니다.',jobQuotes:[],preferenceQuotes:[]};
  assert.equal(parseCareerAnalysis(v,job,experience,preferences).roleFit.status,'판단 보류');
});
test('absent experience gets future-directed question, never model presupposition',()=>{
  const out=parseCareerAnalysis(fixture(),job,experience,preferences);
  assert.ok(out.analysis.items[1].followUpQuestions[0].includes('앞으로'));
  assert.ok(!out.analysis.items[1].followUpQuestions[0].includes('협업 성과'));
  const steps=preparationSteps(out);assert.equal(steps[0].title,'새로 준비할 경험');assert.equal(steps[1].title,'강조할 경험');
});
test('missing description is not equated to no experience',()=>{
  const v=fixture();v.experienceKinds[1]='설명 부족';v.analysis.items[1].experienceQuotes=[];
  const out=parseCareerAnalysis(v,job,experience,preferences);assert.equal(preparationSteps(out)[0].title,'보완할 설명');assert.ok(out.analysis.items[1].followUpQuestions[0].includes('있다면'));
});
test('rejects inconsistent preparation state, missing negative quote and wrong count',()=>{
  for(const mutate of [v=>v.experienceKinds=[],v=>v.experienceKinds[0]='경험 없음',v=>v.analysis.items[1].experienceQuotes=[]]){const v=fixture();mutate(v);assert.throws(()=>parseCareerAnalysis(v,job,experience,preferences));}
});
test('preparation actions capped at three with stable gap-first ordering',()=>{
  const v=parseCareerAnalysis(fixture(),job,experience,preferences);v.analysis.items.push(...v.analysis.items);v.experienceKinds.push(...v.experienceKinds);assert.equal(preparationSteps(v).length,3);assert.equal(preparationSteps(v)[0].kind,'경험 없음');
});
