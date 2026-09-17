import type { AnalysisItem, AnalysisResult } from './analysis-contract.ts';
export type ReviewedItem = AnalysisItem & { confirmed: boolean };
export function startReview(result: AnalysisResult): ReviewedItem[] {
  return result.items.map(item => ({ ...item, experienceQuotes: [...item.experienceQuotes], followUpQuestions: [...item.followUpQuestions], confirmed: false }));
}
export function editReview(item: ReviewedItem, changes: Partial<Pick<AnalysisItem, 'status' | 'experienceQuotes'>>): ReviewedItem {
  return { ...item, ...changes, confirmed: false };
}
export function reviewError(item: ReviewedItem, experience: string) {
  if (item.experienceQuotes.some(quote => !quote.trim() || !experience.includes(quote))) return '경험 원문에 있는 문장을 그대로 인용해 주세요.';
  if (item.status === '근거 있음' && item.experienceQuotes.length === 0) return '근거 있음으로 확정하려면 경험 원문을 연결해 주세요.';
  return '';
}
export function buildDrafts(items: ReviewedItem[], experience: string) {
  return items.flatMap((item, index) => item.confirmed && item.status === '근거 있음' && !reviewError(item, experience)
    ? [{ index, requirement: item.requirement, text: item.experienceQuotes.join('\n'), sources: [...item.experienceQuotes] }] : []);
}
