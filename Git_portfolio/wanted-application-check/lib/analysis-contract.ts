/** AI proposals only; user confirmation is separate UI state. */
export type EvidenceStatus = '근거 있음' | '근거 부족' | '확인 필요';
export type AnalysisItem = {
  requirement: string;
  jobQuote: string;
  experienceQuotes: string[];
  reason: string;
  status: EvidenceStatus;
  followUpQuestions: string[];
};
export type AnalysisResult = {
  schemaVersion: '1.0';
  items: AnalysisItem[];
};

function object(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}
function exactKeys(value: Record<string, unknown>, keys: string[]) {
  return Object.keys(value).length === keys.length && keys.every(key => Object.hasOwn(value, key));
}
function text(value: unknown, max: number): value is string {
  return typeof value === 'string' && value.trim().length > 0 && value.length <= max;
}
function texts(value: unknown, maxCount: number, maxLength: number): value is string[] {
  return Array.isArray(value) && value.length <= maxCount && value.every(item => text(item, maxLength)) && new Set(value).size === value.length;
}

/** Fail closed on malformed, contradictory or non-source-grounded responses. */
export function parseAnalysisResult(value: unknown, job: string, experience: string): AnalysisResult {
  if (!text(job, 12000) || !text(experience, 12000)) throw new Error('분석 입력이 비어 있거나 너무 깁니다.');
  if (!object(value) || !exactKeys(value, ['schemaVersion', 'items']) || value.schemaVersion !== '1.0' || !Array.isArray(value.items) || value.items.length < 1 || value.items.length > 30) {
    throw new Error('분석 결과 형식 또는 버전이 올바르지 않습니다.');
  }
  const items: AnalysisItem[] = value.items.map((item: unknown, index: number) => {
    const fail = () => new Error(`${index + 1}번 분석 항목을 검증할 수 없습니다.`);
    if (!object(item) || !exactKeys(item, ['requirement', 'jobQuote', 'experienceQuotes', 'reason', 'status', 'followUpQuestions'])) throw fail();
    if (!text(item.requirement, 500) || !text(item.jobQuote, 4000) || !texts(item.experienceQuotes, 5, 4000) || !text(item.reason, 2000) || !texts(item.followUpQuestions, 3, 500)) throw fail();
    if (item.status !== '근거 있음' && item.status !== '근거 부족' && item.status !== '확인 필요') throw fail();
    if (!job.includes(item.jobQuote) || item.experienceQuotes.some(quote => !experience.includes(quote))) throw fail();
    if (item.status === '근거 있음' && item.experienceQuotes.length === 0) throw fail();
    if (item.status !== '근거 있음' && item.followUpQuestions.length === 0) throw fail();
    return {
      requirement: item.requirement, jobQuote: item.jobQuote,
      experienceQuotes: [...item.experienceQuotes], reason: item.reason,
      status: item.status, followUpQuestions: [...item.followUpQuestions],
    };
  });
  if (new Set(items.map(item => item.requirement)).size !== items.length) throw new Error('중복된 요구사항이 있습니다.');
  return { schemaVersion: '1.0', items };
}
