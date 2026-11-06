"""One-time import of the supplied studio layout; no source script is executed."""
from pathlib import Path
import re

ROOT = Path(__file__).parent
source = Path(r"C:\Users\ahnse\Downloads\tri_ai_pipeline_studio_gemini_codex_claude.html").read_text(encoding="utf-8")
html = source[:source.index("  <script>\n    // Safe localStorage wrapper")]
html = re.sub(r'  <script src="https://cdn.tailwindcss.com/3.4.17"></script>\n', '', html)
html = re.sub(r'  <link [^\n]+https://fonts[^\n]+\n', '', html)
style = re.search(r'<style>(.*?)</style>', html, re.S).group(1)
html = re.sub(r'<style>.*?</style>', '<link rel="stylesheet" href="/studio.css"><link rel="stylesheet" href="/studio-extra.css">', html, flags=re.S)
html = html.replace("'Inter', 'Noto Sans KR', sans-serif", 'system-ui, sans-serif')
html = re.sub(r'(<select id="localModelSelect"[^>]*>).*?</select>', r'\1<option value="qwen3.5:9b">Ollama · qwen3.5:9b</option></select>', html, flags=re.S)
html = html.replace('누적 학습 데이터: 1건', '누적 후보: 확인 중')
html = html.replace('1~3단계 산출물 종합 감사(QA) & 로컬 모델 자가학습 데이터셋(`.jsonl`) 축적', '1~3단계 원문 검토 및 미검증 학습 후보 보관')
html = html.replace('자동 변환된 로컬 학습용 SFT 데이터셋 (`fine_tune_dataset.jsonl`) & `Modelfile`', '후보 저장 상태 (실제 학습은 별도 승인·검증 필요)')
html = html.replace('4단계 로컬 LLM 분석·학습 지시 프롬프트 (1·2·3단계 산출물 자동 결합)', '4단계 원문 검토 입력 미리보기')
html = html.replace('Local LLM 정합성·보안 감사 리포트 & 학습 요약', 'Local LLM 검토 의견 · 실행 검증 아님')
html = html.replace('4단계 Local LLM 분석·학습 단독 실행', '4단계 로컬 원문 검토')
html = html.replace('+ 현재 산출물을 학습 데이터셋(.jsonl)에 누적 추가', '+ 검토한 원문을 미검증 후보로 저장')
html = html.replace('⬇ 학습용 .jsonl 다운로드', '후보 .jsonl 다운로드').replace('⬇ Ollama Modelfile 다운로드', '프롬프트 설정 Modelfile 다운로드')
html = html.replace('3단계 완료 후 로컬 LLM(Ollama/LM Studio)이 1~3단계 결과물의 코드 결함 여부와 매뉴얼 일치도를 분석합니다...', '원문과 검토 지시가 로컬 Ollama로 전달됩니다. 응답은 테스트 통과나 보안 인증이 아닙니다.')
html = html.replace('▶ 3-AI 전체 파이프라인 실행', '선택한 모드 실행')
html = html.replace('스마트 체이닝 모드', '로컬 연결 확인 중').replace('시뮬레이션/프롬프트 체인 모드', '로컬 연결 확인 중')
html = html.replace('<textarea id="localTrainingJsonlBox"', '<textarea readonly id="localTrainingJsonlBox"')
for i in range(1, 5):
    html = html.replace(f'<textarea id="promptStep{i}"', f'<textarea readonly id="promptStep{i}"')
html = html.replace('<textarea id="outputStep4"', '<textarea readonly id="outputStep4"')
html = html.replace('<main ', '<main ', 1)
controls = '''
<div id="localConnection" class="p-4 bg-slate-900 border border-sky-700 rounded-xl" role="status">연결 확인 중…</div>
<div class="p-4 bg-slate-900 border border-slate-700 rounded-xl space-y-3">
<label>실행 모드 <select id="executionMode" class="bg-slate-950 p-2 rounded"><option value="local">로컬 검토 · 완료된 1~3단계 원문 사용</option><option value="cloud">클라우드 1~3단계 생성 후 로컬 검토</option></select></label>
<label class="block"><input id="studioSanitized" type="checkbox"> 비밀정보·개인정보·고객 원본 데이터를 제거했습니다.</label>
<label class="block"><input id="cloudApproved" type="checkbox"> 클라우드 모드에서 요구사항·설계·코드가 Gemini / OpenAI / Anthropic으로 전송됨을 승인합니다.</label>
<label class="block"><input id="candidateApproved" type="checkbox"> 검토 의견과 현재 원문을 확인했으며 미검증 후보의 로컬 평문 저장을 승인합니다.</label>
<p class="text-xs text-slate-400">로컬 검토 입력 최대 12KB. 모델 검토는 실행 테스트를 대체하지 않습니다. 모드 변경 시 승인은 초기화됩니다. 클라우드 키는 탭 메모리에만 유지됩니다.</p>
<button id="btnDownloadPacket" class="px-3 py-2 rounded bg-slate-700">현재 원문 패킷 JSON 다운로드</button>
</div>
'''
html = html.replace('<section id="tab-pipeline" class="space-y-5">', '<section id="tab-pipeline" class="space-y-5">' + controls)

python_tab = '''<section id="tab-python" class="hidden space-y-5">
<div class="p-5 bg-slate-900 border border-slate-700 rounded-xl space-y-3"><h2 class="font-bold text-lg">Python 실행기 · 동일한 로컬 STEP 4 서버 사용</h2>
<p>표준 라이브러리만 사용합니다. 먼저 스튜디오 서버를 실행하고 원문 패킷 JSON을 내려받으세요.</p>
<pre class="p-3 bg-slate-950 overflow-x-auto">python multi_ai_runner.py --input artifacts.json --sanitized</pre>
<p>후보 저장은 <code>--save-candidate</code>, 클라우드 생성은 <code>--cloud</code>를 명시적으로 추가합니다. 클라우드 사용 시 세 공급자의 API_KEY와 MODEL 환경변수가 필요합니다. 생성 코드는 실행·패키징하지 않습니다.</p>
<button id="btnDownloadOrchestratorPy" class="px-4 py-2 bg-sky-700 rounded">multi_ai_runner.py 다운로드</button>
<button data-copy-target="pythonOrchestratorCode" class="copy-btn px-4 py-2 bg-slate-700 rounded">코드 복사</button>
<textarea id="pythonOrchestratorCode" readonly rows="24" class="w-full bg-slate-950 p-3 font-mono text-xs"></textarea></div></section>'''
html = re.sub(r'<section id="tab-python".*?</section>', python_tab, html, flags=re.S)
n8n_tab = '''<section id="tab-n8n" class="hidden space-y-5">
<div class="p-5 bg-slate-900 border border-slate-700 rounded-xl space-y-3"><h2 class="font-bold text-lg">n8n · 로컬 STEP 4 워크플로우</h2>
<p>호스트 PC에서 실행하는 n8n용입니다. Docker·n8n Cloud용 주소로 변경하지 마세요. 서버를 외부 인터페이스에 열거나 CORS 전체 허용을 설정할 필요가 없습니다.</p>
<p>기본 로컬 경로: Webhook → 입력 검사 → 로컬 세션 → 원문 → Local Audit → 선택적 후보 저장 → 1~4단계 응답. Ping은 모델을 호출하지 않습니다.</p>
<p>클라우드 모드에는 Gemini·Codex·Claude 노드 각각의 Header Auth 자격증명이 필요합니다. 헤더 이름은 <code>X-Provider-Key</code>입니다. API 키를 JSON이나 노드 본문에 넣지 마세요. 모델 ID는 설정 탭에서 입력합니다.</p>
<p>성공·실패·수동 실행 데이터 저장은 워크플로우에서 비활성화됩니다. n8n 실행 화면과 메모리에는 입력이 존재하며, PC 백업·외부 동기화까지 차단하지는 않습니다.</p>
<button id="btnDownloadN8nJson" class="px-4 py-2 bg-emerald-700 rounded">tri_ai_n8n_workflow.json 다운로드</button>
<button data-copy-target="n8nWorkflowJsonBox" class="copy-btn px-4 py-2 bg-slate-700 rounded">JSON 복사</button>
<label class="block">로컬 Webhook URL<input id="inputN8nWebhookUrl" type="url" placeholder="http://127.0.0.1:5678/webhook/tri-ai-pipeline" class="block w-full bg-slate-950 p-2"></label>
<button id="btnSaveN8nWebhook" class="px-3 py-2 bg-emerald-700 rounded">이 탭에서 연동 사용</button>
<button id="btnTestN8nWebhook" class="px-3 py-2 bg-sky-700 rounded">모델 호출 없는 Ping</button>
<button id="btnClearN8nWebhook" class="px-3 py-2 bg-slate-700 rounded">연동 해제</button>
<p id="n8nTestResultBox" role="status">미연결</p><span id="n8nConnStatusTag">미연결</span>
<textarea id="n8nWorkflowJsonBox" readonly rows="24" class="w-full bg-slate-950 p-3 font-mono text-xs"></textarea></div></section>'''
html = re.sub(r'<section id="tab-n8n".*?</section>', n8n_tab, html, flags=re.S)
settings = '''<section id="tab-settings" class="hidden space-y-5"><div class="p-5 bg-slate-900 border border-slate-700 rounded-xl space-y-4">
<h2 class="font-bold text-lg">선택적 클라우드 생성 설정</h2><p>키는 저장장치에 기록하지 않습니다. 새로고침하면 소실됩니다. 실행 시에만 로컬 서버를 거쳐 해당 공급자의 API에 전송됩니다. 클라우드 모델 ID는 이용 가능한 값을 직접 지정하세요.</p>
'''
for label, key_id, model_id in [('Gemini', 'inputGeminiKey', 'modelGemini'), ('OpenAI', 'inputOpenaiKey', 'modelCodex'), ('Anthropic', 'inputClaudeKey', 'modelClaude')]:
    settings += f'<label class="block">{label} API 키<input id="{key_id}" type="password" autocomplete="off" class="block w-full p-2 bg-slate-950"></label><label class="block">{label} 모델 ID<input id="{model_id}" autocomplete="off" class="block w-full p-2 bg-slate-950"></label>'
settings += '''<p>로컬 검토는 고정된 127.0.0.1:8766 서버와 설치된 qwen3.5:9b를 사용합니다.</p><button id="btnClearApiKeys" class="px-3 py-2 bg-slate-700 rounded">현재 탭의 키 지우기</button></div></section>'''
html = re.sub(r'<section id="tab-settings".*?</section>', settings, html, flags=re.S)
html += '<script defer src="/pipeline.js"></script><script defer src="/studio-ui.js"></script><script defer src="/studio.js"></script>\n</body></html>\n'
# Existing layout helpers contain no provider calls and no storage access.
helpers = source[source.index('    // Toast notification helper'):source.index('    // Build dynamic prompts')]
helpers = re.sub(r'let trackerProjects = \[.*?\n    \];', 'let trackerProjects = [];', helpers, flags=re.S)
helpers += source[source.index('    // Render Tracker Cards'):source.index('    // Build Local Python Orchestrator Script')]
helpers = helpers.replace("+ proj.name +", "+ escapeHTML(proj.name) +")
helpers += source[source.index('    // Tab switching'):source.index('    // Initialize all Event Listeners')]
helpers = "function escapeHTML(value) { return String(value).replace(/[&<>\"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c])); }\n" + helpers
ROOT.joinpath('studio.html').write_text(html, encoding='utf-8')
ROOT.joinpath('studio-extra.css').write_text(style.replace("'Inter', 'Noto Sans KR', sans-serif", 'system-ui, sans-serif'), encoding='utf-8')
ROOT.joinpath('studio-ui.js').write_text(helpers, encoding='utf-8')
