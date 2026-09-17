import { parseAnalysisResult, type AnalysisResult } from './analysis-contract.ts';

export type Preferences = { desiredRole: string; focus: string };
export type ExperienceKind = '입증' | '설명 부족' | '경험 없음';
export type CareerAnalysis = {
  schemaVersion: '2.0';
  analysis: AnalysisResult;
  roleFit: { status: '부합' | '부분 부합' | '불일치' | '판단 보류'; reason: string; jobQuotes: string[]; preferenceQuotes: string[] };
  experienceKinds: ExperienceKind[];
};

export function parsePreferences(value: unknown): Preferences {
  if (!value || typeof value !== 'object' || Array.isArray(value)) throw Error('희망 직무를 입력해 주세요.');
  const p = value as Record<string, unknown>;
  if (Object.keys(p).some(k => !['desiredRole', 'focus'].includes(k)) || typeof p.desiredRole !== 'string' || !p.desiredRole.trim() || p.desiredRole.length > 100 || typeof p.focus !== 'string' || p.focus.length > 500) throw Error('희망 직무는 100자, 관심 업무는 500자 이내로 입력해 주세요.');
  return { desiredRole: p.desiredRole.trim(), focus: p.focus.trim() };
}

function record(value: unknown): value is Record<string, unknown> {
  return !!value && typeof value === 'object' && !Array.isArray(value);
}
function keys(value: Record<string, unknown>, expected: string[]) {
  return Object.keys(value).length === expected.length && expected.every(k => Object.hasOwn(value, k));
}
function quotes(value: unknown, source: (quote: string) => boolean): value is string[] {
  return Array.isArray(value) && value.length <= 3 && value.every(q => typeof q === 'string' && !!q.trim() && q.length <= 4000 && source(q)) && new Set(value).size === value.length;
}

export function parseCareerAnalysis(value: unknown, job: string, experience: string, input: Preferences): CareerAnalysis {
  const preferences = parsePreferences(input);
  if (!record(value) || !keys(value, ['schemaVersion', 'analysis', 'roleFit', 'experienceKinds']) || value.schemaVersion !== '2.0') throw Error('적합성 분석 형식을 확인할 수 없습니다.');
  const analysis = parseAnalysisResult(value.analysis, job, experience);
  const fit = value.roleFit;
  if (!record(fit) || !keys(fit, ['status', 'reason', 'jobQuotes', 'preferenceQuotes']) || !['부합', '부분 부합', '불일치', '판단 보류'].includes(fit.status as string) || typeof fit.reason !== 'string' || !fit.reason.trim() || fit.reason.length > 2000 || !quotes(fit.jobQuotes, q => job.includes(q)) || !quotes(fit.preferenceQuotes, q => preferences.desiredRole.includes(q) || preferences.focus.includes(q))) throw Error('직무 적합성의 원문 근거를 확인할 수 없습니다.');
  if (fit.status !== '판단 보류' && (!fit.jobQuotes.length || !fit.preferenceQuotes.length)) throw Error('직무 판단에 필요한 근거가 없습니다.');
  if (!Array.isArray(value.experienceKinds) || value.experienceKinds.length !== analysis.items.length) throw Error('경험 준비 상태가 올바르지 않습니다.');
  const experienceKinds = value.experienceKinds.map((kind, i): ExperienceKind => {
    const item = analysis.items[i];
    if (!['입증', '설명 부족', '경험 없음'].includes(kind) || (kind === '입증') !== (item.status === '근거 있음') || (kind === '경험 없음' && !item.experienceQuotes.length)) throw Error('경험 판정과 준비 방향이 일치하지 않습니다.');
    // Do not display model-generated questions that presuppose unverified experience.
    item.followUpQuestions = kind === '입증' ? [] : kind === '경험 없음'
      ? ['이 요건과 관련해 앞으로 시도할 수 있는 작은 과제나 팀 활동은 무엇인가요? 아직 하지 않은 일을 지원 경험으로 작성하지 마세요.']
      : ['이 요건과 관련한 실제 경험이 있다면 본인의 역할·행동·결과를 추가해 주세요. 없다면 경험이 없다고 적고, 내용이 서로 다르면 사실관계를 정리해 주세요.'];
    return kind as ExperienceKind;
  });
  return { schemaVersion: '2.0', analysis, roleFit: { status: fit.status as CareerAnalysis['roleFit']['status'], reason: fit.reason, jobQuotes: [...fit.jobQuotes], preferenceQuotes: [...fit.preferenceQuotes] }, experienceKinds };
}

export function preparationSteps(result: CareerAnalysis) {
  const priority = { '경험 없음': 0, '설명 부족': 1, '입증': 2 };
  return result.analysis.items.map((item, index) => {
    const kind = result.experienceKinds[index];
    const content = kind === '입증'
      ? { title: '강조할 경험', action: '연결된 실제 경험에서 본인의 역할·행동·결과를 확인하고 지원서 앞부분에 배치하세요. 입력에 없는 성과는 추가하지 마세요.' }
      : kind === '경험 없음'
        ? { title: '새로 준비할 경험', action: '이 요건을 연습할 작은 프로젝트나 팀 활동을 정하세요. 수행 후 역할·작업 과정·결과물을 기록하세요. 아직은 지원서의 실제 경험으로 쓰지 마세요.' }
        : { title: '보완할 설명', action: '관련 경험이 있다면 본인의 역할·행동·결과를 원문에 추가하세요. 없다면 경험이 없다고 명시하고, 상충하는 내용은 먼저 바로잡으세요.' };
    return { index, requirement: item.requirement, kind, ...content };
  }).sort((a, b) => priority[a.kind] - priority[b.kind] || a.index - b.index).slice(0, 3);
}
