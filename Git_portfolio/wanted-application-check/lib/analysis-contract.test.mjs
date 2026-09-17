import test from 'node:test';
import assert from 'node:assert/strict';
import { parseAnalysisResult } from './analysis-contract.ts';
const job = '다른 직군과 협업한 경험이 필요합니다.';
const experience = '팀 프로젝트에서 디자이너와 화면 요구사항을 조율했습니다.';
const valid = () => ({ schemaVersion: '1.0', items: [{
  requirement: '다른 직군과의 협업', jobQuote: job, experienceQuotes: [experience],
  reason: '디자이너와 요구사항을 조율한 경험이 제시되어 있습니다.',
  status: '근거 있음', followUpQuestions: [],
}] });
test('accepts a source-grounded proposal and copies its values', () => {
  const input = valid(); const result = parseAnalysisResult(input, job, experience);
  assert.deepEqual(result, input);
  input.items[0].experienceQuotes.push('변조');
  assert.equal(result.items[0].experienceQuotes.length, 1);
});
test('rejects invented source quotes in either document', () => {
  for (const field of ['jobQuote', 'experienceQuotes']) {
    const input = valid(); input.items[0][field] = field === 'jobQuote' ? '팀장 경험' : ['팀장을 맡았습니다.'];
    assert.throws(() => parseAnalysisResult(input, job, experience));
  }
});
test('evidence-present status requires a quote', () => {
  const input = valid(); input.items[0].experienceQuotes = [];
  assert.throws(() => parseAnalysisResult(input, job, experience));
});
test('insufficient and uncertain require actionable follow-up questions', () => {
  for (const status of ['근거 부족', '확인 필요']) {
    const input = valid(); input.items[0].status = status;
    assert.throws(() => parseAnalysisResult(input, job, experience));
    input.items[0].followUpQuestions = ['협업에서 직접 맡은 역할과 결과는 무엇인가요?'];
    assert.equal(parseAnalysisResult(input, job, experience).items[0].status, status);
  }
});
test('missing evidence can have no quote without claiming lack of ability', () => {
  const input = valid(); Object.assign(input.items[0], { status: '근거 부족', experienceQuotes: [], reason: '입력된 경험에서 관련 설명을 찾지 못했습니다.', followUpQuestions: ['다른 직군과 함께 수행한 실제 사례가 있나요?'] });
  assert.equal(parseAnalysisResult(input, job, experience).items[0].experienceQuotes.length, 0);
});
test('rejects wrong versions, extra fields, unknown statuses and empty results', () => {
  const bad = [null, [], {}, {...valid(), schemaVersion:'2.0'}, {...valid(), score:100}, {...valid(), items:[]}];
  const status = valid(); status.items[0].status = '합격'; bad.push(status);
  const extra = valid(); extra.items[0].confirmed = true; bad.push(extra);
  for (const input of bad) assert.throws(() => parseAnalysisResult(input, job, experience));
});
test('rejects duplicate requirements and oversized results', () => {
  const input = valid(); input.items.push({...input.items[0]});
  assert.throws(() => parseAnalysisResult(input, job, experience));
  input.items = Array.from({length:31}, () => valid().items[0]);
  assert.throws(() => parseAnalysisResult(input, job, experience));
});
test('rejects blank input and whitespace-only explanation', () => {
  assert.throws(() => parseAnalysisResult(valid(), ' ', experience));
  const input = valid(); input.items[0].reason = '  ';
  assert.throws(() => parseAnalysisResult(input, job, experience));
});
