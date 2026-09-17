'use client';
import { useEffect, useRef, useState } from 'react';
import { validateInputs } from '@/lib/evidence';
import { type AnalysisResult, type EvidenceStatus } from '@/lib/analysis-contract';
import { startReview, editReview, reviewError, buildDrafts, type ReviewedItem } from '@/lib/review-state';
import { parsePreferences, parseCareerAnalysis, preparationSteps, type CareerAnalysis } from '@/lib/career-guidance';

const field = 'w-full rounded-xl border border-slate-300 bg-white p-4 text-base leading-7 focus:outline-none focus:ring-2 focus:ring-blue-600';
const button = 'rounded-xl bg-blue-700 px-5 py-3 font-semibold text-white hover:bg-blue-800 disabled:opacity-50';
export default function EvidenceFit({ aiEnabled }: { aiEnabled: boolean }) {
  const [job, setJob] = useState('');
  const [experience, setExperience] = useState('');
  const [consent, setConsent] = useState(false);
  const [role, setRole] = useState('');
  const [customRole, setCustomRole] = useState('');
  const [focus, setFocus] = useState('');
  const [career, setCareer] = useState<CareerAnalysis | null>(null);
  const [errors, setErrors] = useState({job:'', experience:''});
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);
  const [analysis, setAnalysis] = useState<AnalysisResult | null>(null);
  const [reviews, setReviews] = useState<ReviewedItem[]>([]);
  const [rowErrors, setRowErrors] = useState<Record<number,string>>({});
  const [draftVisible, setDraftVisible] = useState(false);
  const [copyMessage, setCopyMessage] = useState('');
  const jobRef = useRef<HTMLTextAreaElement>(null);
  const experienceRef = useRef<HTMLTextAreaElement>(null);
  const headingRef = useRef<HTMLHeadingElement>(null);
  const requestRef = useRef<AbortController | null>(null);
  useEffect(() => () => requestRef.current?.abort(), []);

  async function runAnalysis() {
    if (requestRef.current) return;
    if (!aiEnabled) { setError('무료 사용 설정 확인을 위해 AI 분석을 일시 중지했습니다.'); return; }
    let preferences;
    try { preferences = parsePreferences({desiredRole:role==='기타'?customRole:role,focus}); }
    catch (cause) { setError(cause instanceof Error?cause.message:'희망 직무를 입력해 주세요.'); return; }
    const next = validateInputs(job, experience);
    setErrors(next); setError('');
    if (next.job || next.experience) { (next.job ? jobRef : experienceRef).current?.focus(); return; }
    if (!consent) { setError('입력 내용을 Google Gemini로 보내는 데 동의해 주세요.'); return; }
    const controller = new AbortController();
    requestRef.current = controller;
    setBusy(true);
    const timer = setTimeout(() => controller.abort('timeout'), 55000);
    try {
      const response = await fetch('/api/analyze', {
        method:'POST', headers:{'content-type':'application/json'},
        body:JSON.stringify({job,experience,consent,preferences}), signal:controller.signal,
      });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload && typeof payload === 'object' && 'error' in payload && typeof payload.error === 'string' ? payload.error : '분석에 실패했습니다.');
      if (controller.signal.aborted) return;
      const parsedCareer = parseCareerAnalysis(payload, job, experience, preferences);
      const parsed = parsedCareer.analysis;
      setCareer(parsedCareer); setAnalysis(parsed); setReviews(startReview(parsed)); setRowErrors({});
      setDraftVisible(false); setCopyMessage('');
      requestAnimationFrame(() => headingRef.current?.focus());
    } catch (cause) {
      setError(controller.signal.aborted ? (controller.signal.reason === 'timeout' ? '분석 시간이 초과되었습니다. 다시 시도해 주세요.' : '분석을 취소했습니다.') : cause instanceof Error ? cause.message : '연결에 실패했습니다. 다시 시도해 주세요.');
    } finally {
      clearTimeout(timer); requestRef.current = null; setBusy(false);
    }
  }
  function edit(index:number, changes:Parameters<typeof editReview>[1]) {
    setReviews(previous => previous.map((item,i) => i === index ? editReview(item,changes) : item));
    setRowErrors(previous => ({...previous,[index]:''}));
    setDraftVisible(false); setCopyMessage('');
  }
  function confirm(index:number) {
    const message = reviewError(reviews[index],experience);
    setRowErrors(previous => ({...previous,[index]:message}));
    if (!message) setReviews(previous => previous.map((item,i) => i === index ? {...item,confirmed:!item.confirmed} : item));
    setDraftVisible(false); setCopyMessage('');
  }
  const drafts = buildDrafts(reviews,experience);
  async function copyDraft() {
    try {
      await navigator.clipboard.writeText(drafts.map(d => d.requirement+'\n'+d.text).join('\n\n'));
      setCopyMessage('초안을 복사했습니다.');
    } catch { setCopyMessage('복사하지 못했습니다. 아래 초안을 직접 선택해 복사해 주세요.'); }
  }
  return <main className="min-h-screen bg-[#f6f8fc] px-5 py-8 text-slate-950 sm:px-10"><div className="mx-auto max-w-5xl">
    <header className="mb-8 flex flex-wrap items-center justify-between gap-3">
      <p className="text-xl font-bold">에비던스핏 <span className="text-base font-normal text-slate-500">EvidenceFit</span></p>
      <span className="rounded-full bg-blue-100 px-4 py-2 text-sm text-blue-900">공고와 경험을 근거로 연결</span>
    </header>
    {!analysis ? <form noValidate onSubmit={event=>{event.preventDefault();void runAnalysis();}} className="rounded-2xl bg-white p-6 shadow-sm sm:p-10">
      <h1 className="text-3xl font-bold">이 공고에 어떤 경험을 쓸 수 있을까요?</h1>
      <p className="mt-4 leading-7 text-slate-600">희망 직무와 공고가 맞는지, 내 경험에서 무엇을 강조하고 준비할지 먼저 확인하세요. 이후 원문을 검토해 지원서에 사용할 근거를 직접 확정합니다.</p>
      {!aiEnabled&&<p role="status" className="mt-5 rounded-xl border border-amber-200 bg-amber-50 p-4 leading-7">무료 사용 설정을 확인하는 동안 AI 분석을 일시 중지했습니다. 현재 입력은 Gemini로 전송되지 않습니다.</p>}
      <fieldset className="mt-8 rounded-xl border border-slate-200 p-5">
        <legend className="px-2 text-lg font-semibold">먼저, 원하는 일을 알려 주세요</legend>
        <label htmlFor="desired-role" className="mb-2 block font-semibold">희망 직무 (필수)</label>
        <select id="desired-role" className={field} value={role} disabled={busy} onChange={e=>{setRole(e.target.value);setError('');}}>
          <option value="">직무를 선택해 주세요</option><option>데이터 분석가</option><option>데이터 엔지니어</option><option>데이터 사이언티스트</option><option value="기타">기타 · 직접 입력</option>
        </select>
        {role==='기타'&&<div className="mt-4"><label htmlFor="custom-role" className="mb-2 block font-semibold">희망 직무 직접 입력</label><input id="custom-role" className={field} value={customRole} disabled={busy} maxLength={100} onChange={e=>setCustomRole(e.target.value)}/></div>}
        <label htmlFor="focus" className="mb-2 mt-4 block font-semibold">특히 하고 싶은 업무 (선택)</label>
        <input id="focus" className={field} value={focus} disabled={busy} maxLength={500} onChange={e=>setFocus(e.target.value)} placeholder="예: 사용자 행동 분석, 데이터 파이프라인 구축"/>
      </fieldset>
      <div className="mt-8 grid gap-6 md:grid-cols-2">
        <div><label htmlFor="job" className="mb-2 block font-semibold">채용공고</label>
          <p id="job-help" className="mb-3 text-sm leading-6 text-slate-600">자격요건과 우대사항을 포함한 공고를 붙여 넣으세요.</p>
          <textarea ref={jobRef} id="job" rows={10} value={job} disabled={busy} maxLength={12000} aria-invalid={!!errors.job} aria-describedby="job-help job-error" onChange={e=>{setJob(e.target.value);setErrors(p=>({...p,job:''}));}} placeholder="예: 다른 직군과 협업한 경험, 분석 결과를 명확하게 설명하는 역량" className={field}/>
          <p id="job-error" role="alert" className="mt-2 text-sm text-red-700">{errors.job}</p><p className="text-right text-sm text-slate-500">{job.length.toLocaleString()} / 12,000자</p>
        </div>
        <div><label htmlFor="experience" className="mb-2 block font-semibold">이력서 · 프로젝트 경험</label>
          <p id="experience-help" className="mb-3 text-sm leading-6 text-slate-600">본인의 역할, 수행한 일과 결과를 적어 주세요.</p>
          <textarea ref={experienceRef} id="experience" rows={10} value={experience} disabled={busy} maxLength={12000} aria-invalid={!!errors.experience} aria-describedby="experience-help experience-error" onChange={e=>{setExperience(e.target.value);setErrors(p=>({...p,experience:''}));}} placeholder="예: 팀 프로젝트에서 디자이너와 화면 요구사항을 조율하고, 분석 결과를 팀 회의에서 설명했습니다." className={field}/>
          <p id="experience-error" role="alert" className="mt-2 text-sm text-red-700">{errors.experience}</p><p className="text-right text-sm text-slate-500">{experience.length.toLocaleString()} / 12,000자</p>
        </div>
      </div>
      <div className="mt-6 rounded-xl bg-slate-50 p-4 text-sm leading-6">
        <p>분석할 때 희망 직무·관심 업무와 공고·경험 전문이 서버를 거쳐 Google Gemini로 전송됩니다. 이름·연락처·기밀정보는 제거해 주세요. 이 앱은 입력을 저장하지 않으며 새로고침하면 사라집니다. Google의 데이터 처리 정책은 별도로 적용됩니다.</p>
        <a className="text-blue-700 underline" href="https://ai.google.dev/gemini-api/terms" target="_blank" rel="noreferrer">Gemini 데이터 이용 조건 확인</a>
        <label className="mt-3 flex items-start gap-3"><input type="checkbox" checked={consent} disabled={busy} onChange={e=>setConsent(e.target.checked)} className="mt-1 h-4 w-4"/>입력 내용을 Google Gemini로 전송하는 데 동의합니다.</label>
      </div>
      <p role="alert" className="mt-4 text-red-700">{error}</p>
      <div className="mt-4 flex gap-3"><button className={button} disabled={busy||!aiEnabled} type="submit">{!aiEnabled?'AI 분석 일시 중지':busy?'분석 중…':'AI로 근거 찾기'}</button>{busy&&<button type="button" className="rounded-xl border px-5 py-3" onClick={()=>requestRef.current?.abort()}>분석 취소</button>}</div>
      <p aria-live="polite" className="mt-3 text-sm text-slate-600">{busy?'공고와 경험을 대조하고 있습니다. 잠시 기다려 주세요.':''}</p>
    </form> : <section aria-labelledby="review-title">
      <div className="mb-6 flex flex-wrap items-center justify-between gap-4"><h1 id="review-title" ref={headingRef} tabIndex={-1} className="text-3xl font-bold">적합성 요약과 준비 방향</h1>
        <button className="rounded-xl border bg-white px-5 py-3" onClick={()=>{setAnalysis(null);setCareer(null);setReviews([]);setDraftVisible(false);setError('');setCopyMessage('');requestAnimationFrame(()=>jobRef.current?.focus());}}>입력 보완 · 다시 분석</button>
      </div>
      <p className="mb-5 leading-7 text-slate-600">AI 제안은 경력 인증이나 합격 예측이 아닙니다. ‘근거 부족’은 입력에 충분한 설명이 없다는 뜻입니다. 각 원문과 연결 이유를 검토한 뒤 확정하세요. 다시 분석하면 이전 확인과 초안은 초기화됩니다.</p>
      {career&&<div className="mb-8 space-y-5">
        <p className="text-sm leading-6 text-slate-600">아래 요약과 준비 방향은 최초 AI 분석 기준입니다. 근거 검토에서 판정을 수정해도 이 요약은 바뀌지 않으며, 입력을 보완해 다시 분석하면 갱신됩니다.</p>
        <div className="grid gap-5 md:grid-cols-2">
          <section className="rounded-2xl bg-white p-6"><h2 className="text-xl font-bold">희망 직무와 공고의 일치</h2><p className="mt-3 break-words">희망 직무: {role==='기타'?customRole:role}{focus&&` · 관심 업무: ${focus}`}</p><p className="mt-3 font-semibold text-blue-800">AI 제안: {career.roleFit.status}</p><p className="mt-3 break-words leading-7">{career.roleFit.reason}</p><details className="mt-4"><summary className="cursor-pointer">판단에 사용한 원문</summary><p className="mt-3 font-semibold">내 희망 내용</p>{career.roleFit.preferenceQuotes.map((q,i)=><blockquote key={i} className="mt-2 break-words">{q}</blockquote>)}<p className="mt-3 font-semibold">공고</p>{career.roleFit.jobQuotes.map((q,i)=><blockquote key={i} className="mt-2 break-words">{q}</blockquote>)}</details></section>
          <section className="rounded-2xl bg-white p-6"><h2 className="text-xl font-bold">내 경험과 요구사항의 부합</h2><p className="mt-3 leading-7">요건별 근거 상태이며, 합격 가능성이나 자격 충족을 보장하는 점수가 아닙니다.</p><ul className="mt-4 space-y-3">{(['근거 있음','근거 부족','확인 필요'] as const).map(status=><li key={status}><span className="font-semibold">{status}: {analysis.items.filter(item=>item.status===status).length}개</span><ul className="mt-2 list-disc pl-5 text-sm leading-6">{analysis.items.filter(item=>item.status===status).map((item,i)=><li key={i} className="break-words">{item.requirement}</li>)}</ul></li>)}</ul></section>
        </div>
        <section className="rounded-2xl bg-white p-6"><h2 className="text-xl font-bold">지원 준비 방향</h2><p className="mt-3 text-sm leading-6 text-slate-600">경험 준비 → 설명 보완 → 강점 정리 순서로 최대 3개를 제안합니다. 앞으로 할 일은 이미 수행한 경험과 구분하세요.</p><ol className="mt-4 space-y-4">{preparationSteps(career).map((step,i)=><li key={step.index} className="rounded-xl bg-slate-50 p-4"><h3 className="font-semibold">{i+1}. {step.title}</h3><p className="mt-2 break-words font-medium">{step.requirement}</p><p className="mt-2 leading-7">{step.action}</p></li>)}</ol></section>
      </div>}
      <h2 className="mb-4 text-2xl font-bold">요구사항별 근거 검토</h2>
      <p aria-live="polite" className="mb-5">전체 {reviews.length}개 · 확인 완료 {reviews.filter(r=>r.confirmed).length}개 · 초안에 사용할 근거 {drafts.length}개</p>
      <details className="mb-5 rounded-xl bg-white p-5"><summary className="cursor-pointer font-semibold">입력 원문 보기</summary><h2 className="mt-4 font-semibold">공고</h2><p className="whitespace-pre-wrap break-words leading-7">{job}</p><h2 className="mt-4 font-semibold">경험</h2><p className="whitespace-pre-wrap break-words leading-7">{experience}</p></details>
      <div className="space-y-5">{reviews.map((row,index)=><article key={index} className="rounded-2xl border border-slate-200 bg-white p-6">
        <h2 className="break-words text-xl font-bold">{index+1}. {row.requirement}</h2>
        <p className="mt-3 text-sm font-semibold text-blue-800">AI 제안: {analysis.items[index].status}</p>
        <p className="mt-3 font-semibold">공고 원문</p><blockquote className="mt-2 whitespace-pre-wrap break-words border-l-4 border-blue-200 pl-4 leading-7">{row.jobQuote}</blockquote>
        <p className="mt-4 font-semibold">AI가 연결한 이유</p><p className="mt-2 break-words leading-7">{row.reason}</p>
        <details className="mt-3 text-sm"><summary className="cursor-pointer">AI가 제안한 경험 원문</summary>{analysis.items[index].experienceQuotes.length?analysis.items[index].experienceQuotes.map((q,i)=><p key={i} className="mt-2 whitespace-pre-wrap break-words">{q}</p>):<p className="mt-2">관련 원문을 찾지 못했습니다.</p>}</details>
        {row.experienceQuotes.map((quote,qIndex)=><div key={qIndex} className="mt-4"><label htmlFor={'quote-'+index+'-'+qIndex} className="mb-2 block font-semibold">경험 원문 {qIndex+1}</label><textarea id={'quote-'+index+'-'+qIndex} rows={3} className={field} value={quote} maxLength={4000} onChange={e=>edit(index,{experienceQuotes:row.experienceQuotes.map((q,i)=>i===qIndex?e.target.value:q)})}/><button className="mt-2 text-sm text-blue-700 underline" onClick={()=>edit(index,{experienceQuotes:row.experienceQuotes.filter((_,i)=>i!==qIndex)})}>이 인용 제외</button></div>)}
        <button className="mt-4 rounded-lg border px-4 py-2 disabled:opacity-50" disabled={row.experienceQuotes.length>=5} onClick={()=>edit(index,{experienceQuotes:[...row.experienceQuotes,'']})}>경험 원문 추가</button>
        <label htmlFor={'status-'+index} className="mb-2 mt-4 block font-semibold">내 검토 결과</label><select id={'status-'+index} className={field} value={row.status} onChange={e=>edit(index,{status:e.target.value as EvidenceStatus})}><option>근거 있음</option><option>근거 부족</option><option>확인 필요</option></select>
        {row.followUpQuestions.length>0&&<div className="mt-4 rounded-xl bg-amber-50 p-4"><h3 className="font-semibold">경험을 보완할 질문</h3><ul className="mt-2 list-disc space-y-2 pl-5">{row.followUpQuestions.map((q,i)=><li key={i}>{q}</li>)}</ul><p className="mt-3 text-sm">답할 수 있는 실제 경험은 ‘입력 보완’에서 추가한 후 다시 분석하세요.</p></div>}
        <p role="alert" className="mt-3 text-red-700">{rowErrors[index]}</p>
        <button className={'mt-4 '+button} onClick={()=>confirm(index)}>{row.confirmed?'확인 완료 · 취소하기':'원문과 연결을 검토했습니다'}</button>
      </article>)}</div>
      <section className="mt-8 rounded-2xl bg-white p-6">
        <h2 className="text-2xl font-bold">지원서 초안</h2><p className="mt-3 leading-7 text-slate-600">직접 확인한 ‘근거 있음’ 항목의 경험 원문만 요구사항별로 묶습니다. 새 경력이나 성과를 덧붙이지 않는 원문 기반 초안입니다.</p>
        <button className={'mt-4 '+button} disabled={!drafts.length} onClick={()=>setDraftVisible(true)}>확인한 근거로 초안 만들기</button>
        {!drafts.length&&<p className="mt-3 text-sm">원문이 있는 항목을 ‘근거 있음’으로 확인하면 초안을 만들 수 있습니다.</p>}
        {draftVisible&&<div>{drafts.map(d=><article key={d.index} className="mt-5 rounded-xl border p-5"><h3 className="font-semibold">{d.requirement}</h3><p className="mt-3 whitespace-pre-wrap break-words leading-7">{d.text}</p><details className="mt-3 text-sm"><summary className="cursor-pointer">사용한 원문 근거</summary>{d.sources.map((s,i)=><blockquote key={i} className="mt-2 whitespace-pre-wrap break-words">{s}</blockquote>)}</details></article>)}<button className="mt-4 rounded-lg border px-4 py-3" onClick={()=>void copyDraft()}>초안 복사</button><p role="status" className="mt-2">{copyMessage}</p></div>}
      </section>
    </section>}
  </div></main>;
}
