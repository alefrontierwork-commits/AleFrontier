'use client';

import { useState } from 'react';

const steps = ['입력', '결과'];

function getKeyword(text: string) {
  const normalized = text.trim().replace(/\s+/g, ' ');
  return normalized.split(/[,.·:;\n]/)[0] || '입력한 지원 맥락';
}

export default function Home() {
  const [step, setStep] = useState(0);
  const [context, setContext] = useState(
    '데이터 엔지니어 직무에 지원하며 SQL, 데이터 품질 검증, 협업 경험을 강조하고 싶습니다.',
  );
  const [submittedContext, setSubmittedContext] = useState(context);

  function showResult() {
    const value = context.trim();
    if (!value) return;
    setSubmittedContext(value);
    setStep(1);
  }

  return (
    <main className="min-h-screen bg-[#f6f8fc] text-slate-950">
      <div className="mx-auto flex min-h-screen max-w-5xl flex-col px-5 py-7 sm:px-10">
        <header className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <span
              aria-hidden="true"
              className="grid h-10 w-10 place-items-center rounded-2xl bg-[#3563e9] text-lg font-black text-white"
            >
              W
            </span>
            <div>
              <p className="text-sm font-bold">지원서 진단</p>
              <p className="text-xs text-slate-500">
                한 문장으로 정리하는 지원 준비
              </p>
            </div>
          </div>
          <span className="rounded-full bg-white px-3 py-1.5 text-xs font-medium text-slate-500 shadow-sm">
            프로토타입
          </span>
        </header>
        <section className="mx-auto flex w-full max-w-3xl flex-1 flex-col justify-center py-12">
          <nav
            aria-label="진행 단계"
            className="mb-10 flex items-center justify-center gap-2"
          >
            {steps.map((label, index) => (
              <div key={label} className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={() => index === 0 && setStep(0)}
                  aria-current={index === step ? 'step' : undefined}
                  className={`grid h-8 w-8 place-items-center rounded-full text-xs font-bold ${index <= step ? 'bg-[#3563e9] text-white' : 'bg-slate-200 text-slate-500'}`}
                >
                  {index + 1}
                </button>
                <span
                  className={`text-sm font-medium ${index === step ? 'text-slate-950' : 'text-slate-400'}`}
                >
                  {label}
                </span>
                {index < steps.length - 1 && (
                  <span className="mx-2 h-px w-12 bg-slate-200 sm:w-20" />
                )}
              </div>
            ))}
          </nav>
          {step === 0 ? (
            <form
              onSubmit={(event) => {
                event.preventDefault();
                showResult();
              }}
              className="rounded-[2rem] bg-white p-8 shadow-[0_24px_60px_rgba(36,60,120,0.1)] sm:p-12"
            >
              <p className="text-sm font-bold text-[#3563e9]">ONE INPUT</p>
              <h1 className="mt-3 text-3xl font-black leading-tight sm:text-4xl">
                지원 맥락을 한 문장으로
                <br />
                입력해 주세요.
              </h1>
              <p className="mt-4 max-w-xl text-base leading-7 text-slate-600">
                지원 직무, 공고에서 보이는 요구사항, 본인의 경험 중 연결하고
                싶은 내용을 자유롭게 적으세요.
              </p>
              <label
                className="mt-8 grid gap-2 text-sm font-bold"
                htmlFor="application-context"
              >
                지원 맥락
                <textarea
                  id="application-context"
                  value={context}
                  onChange={(event) => setContext(event.target.value)}
                  required
                  placeholder="예: 데이터 분석 직무에 지원하며 SQL과 고객 데이터 분석 프로젝트 경험을 강조하고 싶습니다."
                  className="min-h-40 rounded-2xl border border-slate-200 px-4 py-4 text-base font-normal leading-7 outline-none transition focus:border-[#3563e9] focus:ring-4 focus:ring-blue-100"
                />
              </label>
              <button
                type="submit"
                className="mt-7 rounded-2xl bg-[#3563e9] px-6 py-4 text-sm font-bold text-white shadow-lg shadow-blue-200 transition hover:bg-[#274fc5] focus-visible:outline-4 focus-visible:outline-offset-2 focus-visible:outline-blue-300"
              >
                진단 결과 보기 →
              </button>
            </form>
          ) : (
            <section
              aria-live="polite"
              className="rounded-[2rem] bg-white p-8 shadow-[0_24px_60px_rgba(36,60,120,0.1)] sm:p-12"
            >
              <p className="text-sm font-bold text-[#3563e9]">RESULT</p>
              <h1 className="mt-3 text-3xl font-black leading-tight">
                지원서의 시작점
              </h1>
              <p className="mt-3 text-base leading-7 text-slate-600">
                입력한 내용에서 바로 쓸 수 있는 정리 순서입니다.
              </p>
              <div className="mt-8 grid gap-4 sm:grid-cols-3">
                <article className="rounded-2xl border border-blue-100 bg-blue-50 p-5">
                  <p className="text-xs font-bold text-[#3563e9]">
                    01. 공고 연결
                  </p>
                  <p className="mt-3 text-sm leading-6 text-slate-700">
                    “{getKeyword(submittedContext)}”을 지원 동기와 경험이 만나는
                    첫 문장에 두세요.
                  </p>
                </article>
                <article className="rounded-2xl border border-emerald-100 bg-emerald-50 p-5">
                  <p className="text-xs font-bold text-emerald-700">
                    02. 경험 근거
                  </p>
                  <p className="mt-3 text-sm leading-6 text-slate-700">
                    직접 맡은 역할, 사용한 방법, 확인한 결과를 한 사례로 이어서
                    적으세요.
                  </p>
                </article>
                <article className="rounded-2xl border border-amber-100 bg-amber-50 p-5">
                  <p className="text-xs font-bold text-amber-700">
                    03. 보완 질문
                  </p>
                  <p className="mt-3 text-sm leading-6 text-slate-700">
                    “그래서 이 직무에서 무엇을 할 수 있는가?”에 한 문장으로 답해
                    보세요.
                  </p>
                </article>
              </div>
              <div className="mt-7 rounded-2xl bg-slate-950 p-6 text-white">
                <p className="text-xs font-bold text-blue-300">
                  입력한 지원 맥락
                </p>
                <p className="mt-3 text-base leading-7 text-slate-200">
                  {submittedContext}
                </p>
              </div>
              <button
                type="button"
                onClick={() => setStep(0)}
                className="mt-8 rounded-xl px-4 py-3 text-sm font-bold text-slate-600 transition hover:bg-slate-100"
              >
                ← 입력 수정
              </button>
            </section>
          )}
        </section>
        <footer className="text-center text-xs text-slate-400">
          개인 지원 준비용 프로토타입 · 입력 내용은 브라우저 밖으로 전송되지
          않습니다.
        </footer>
      </div>
    </main>
  );
}
