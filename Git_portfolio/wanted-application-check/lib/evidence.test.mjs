import test from 'node:test';
import assert from 'node:assert/strict';
import { prepareReview, validateInputs, validateReview } from './evidence.ts';
test('rejects whitespace and oversized input', () => {
  assert.ok(validateInputs(' \n ', '경험').job);
  assert.ok(validateInputs('SQL', '\t').experience);
  assert.ok(validateInputs('a'.repeat(12001), '경험').job);
  assert.throws(() => prepareReview(' ', '경험'));
});
test('preserves requirements and never invents evidence', () => {
  const rows = prepareReview('SQL 활용\r\n\nPython 경험\nSQL 활용', 'SQL 경험이 없습니다.');
  assert.equal(rows.length, 2);
  assert.equal(rows[0].requirement, 'SQL 활용');
  assert.ok(rows.every(row => row.status === '확인 필요' && row.quote === ''));
});
test('requires exact source quote for evidence', () => {
  const source = 'SQL로 주문 데이터를 집계했습니다.';
  assert.ok(validateReview('근거 있음', '', source));
  assert.ok(validateReview('근거 있음', '매출을 30% 높였습니다.', source));
  assert.equal(validateReview('근거 있음', source, source), '');
});
test('partial evidence cannot be marked missing', () => {
  assert.ok(validateReview('근거 부족', 'SQL', 'SQL 경험'));
  assert.equal(validateReview('근거 부족', '', 'SQL 경험'), '');
});
