// budget_tracker_script.gs의 순수 헬퍼 함수(parseEntryDate_, normalizeType_)를
// 실제 소스 그대로 로드해서 검증한다. 이 함수들이 데이터 클렌징 툴킷의
// buildValidatedDate()와 동일한 오버플로우 방지 패턴을 쓰고 있는지 잠근다.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import vm from 'node:vm';

const scriptPath = path.join(path.dirname(fileURLToPath(import.meta.url)), 'budget_tracker_script.gs');
const source = readFileSync(scriptPath, 'utf8');

function loadSandbox() {
  const sandbox = {};
  vm.createContext(sandbox);
  vm.runInContext(source, sandbox, { filename: scriptPath });
  return sandbox;
}

const sandbox = loadSandbox();
const parseEntryDate_ = sandbox.parseEntryDate_;
const normalizeType_ = sandbox.normalizeType_;

test('parseEntryDate_ accepts a well-formed YYYY-MM-DD string', () => {
  const d = parseEntryDate_('2026-01-13');
  assert.equal(d.getFullYear(), 2026);
  assert.equal(d.getMonth(), 0);
  assert.equal(d.getDate(), 13);
});

test('parseEntryDate_ defaults to today when the input is blank', () => {
  const before = new Date();
  const d = parseEntryDate_('  ');
  const after = new Date();
  assert.ok(d.getTime() >= before.setHours(0, 0, 0, 0) && d.getTime() <= after.getTime() + 1000);
});

test('parseEntryDate_ rejects a non-ISO format outright (no guessing)', () => {
  assert.equal(parseEntryDate_('01/13/2026'), null);
  assert.equal(parseEntryDate_('13.01.2026'), null);
});

test('parseEntryDate_ rejects an impossible day-of-month instead of rolling over', () => {
  // Feb 31 would silently become March 3 without the round-trip check.
  assert.equal(parseEntryDate_('2026-02-31'), null);
});

test('parseEntryDate_ rejects Feb 29 on a non-leap year', () => {
  assert.equal(parseEntryDate_('2026-02-29'), null);
});

test('parseEntryDate_ accepts Feb 29 on a leap year', () => {
  const d = parseEntryDate_('2024-02-29');
  assert.equal(d.getFullYear(), 2024);
  assert.equal(d.getMonth(), 1);
  assert.equal(d.getDate(), 29);
});

test('parseEntryDate_ rejects an invalid month number', () => {
  assert.equal(parseEntryDate_('2026-13-01'), null);
});

test('normalizeType_ accepts Income/Expense case-insensitively', () => {
  assert.equal(normalizeType_('income'), 'Income');
  assert.equal(normalizeType_('INCOME'), 'Income');
  assert.equal(normalizeType_(' Expense '), 'Expense');
});

test('normalizeType_ rejects anything else', () => {
  assert.equal(normalizeType_('savings'), null);
  assert.equal(normalizeType_(''), null);
});
