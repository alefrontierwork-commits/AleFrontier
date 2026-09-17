export type Status = '확인 필요' | '근거 있음' | '근거 부족';
export type Review = { requirement: string; quote: string; status: Status };
export function validateInputs(job: string, experience: string) {
  return {
    job: !job.trim() ? '채용공고의 요구사항을 입력해 주세요.' : job.length > 12000 ? '채용공고는 12,000자 이내로 입력해 주세요.' : '',
    experience: !experience.trim() ? '이력서 또는 프로젝트 경험을 입력해 주세요.' : experience.length > 12000 ? '경험은 12,000자 이내로 입력해 주세요.' : '',
  };
}
export function prepareReview(job: string, experience: string): Review[] {
  const errors = validateInputs(job, experience);
  if (errors.job || errors.experience) throw new Error(errors.job || errors.experience);
  return [...new Set(job.split(/\r?\n/).map(line => line.trim()).filter(Boolean))]
    .map(requirement => ({ requirement, quote: '', status: '확인 필요' }));
}
export function validateReview(status: Status, quote: string, experience: string) {
  if (quote && !experience.includes(quote)) return '경험 원문에 있는 문장을 그대로 붙여 넣어 주세요.';
  if (status === '근거 있음' && !quote.trim()) return '근거 있음으로 표시하려면 경험 원문을 인용해 주세요.';
  if (status === '근거 부족' && quote.trim()) return '일부 근거가 있다면 확인 필요로 남겨 주세요. 근거 부족은 인용문을 비운 뒤 선택할 수 있습니다.';
  return '';
}
