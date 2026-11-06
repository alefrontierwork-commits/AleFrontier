'use strict';
const $ = id => document.getElementById(id);
let localSession;
let n8nUrl = '';
let auditRecord;
let isPipelineRunning = false;
const stepStates = ['idle', 'idle', 'idle', 'idle'];
let pythonExport = window.STUDIO_PYTHON_SOURCE || '';

function currentPacket() {
  const format = $('deliveryFormat');
  return {
    requirements: '[Project] ' + $('projectTitle').value.trim() + '\n[Delivery] ' + format.options[format.selectedIndex].text + '\n' + $('projectRequirements').value.trim(),
    design: $('outputStep1').value.trim(), code: $('outputStep2').value.trim(), manual: $('outputStep3').value.trim(),
    sanitized: $('studioSanitized').checked
  };
}
function cloudModels() { return { gemini: $('modelGemini').value.trim(), codex: $('modelCodex').value.trim(), claude: $('modelClaude').value.trim() }; }
function refreshPromptsFromInputs() {
  Pipeline.prompts(currentPacket()).forEach((text, index) => { $('promptStep' + (index + 1)).value = text; });
}
function setStepVisualState(step, state, message) {
  stepStates[step - 1] = state;
  const badge = $('badgeStep' + step);
  if (badge) badge.textContent = message || ({ idle: '미검토', running: '처리 중', done: '응답 수신', error: '실패' }[state]);
  if ($('subStatusStep' + step)) $('subStatusStep' + step).textContent = message || badge.textContent;
  $('cardStep' + step)?.classList.toggle('step-active', state === 'running');
  const count = stepStates.filter(s => s === 'done').length;
  updateMasterProgress(Math.round(count / 4 * 100), state === 'error' ? '실패 · 완료로 처리하지 않음' : '모델 응답 ' + count + '/4 · 실행 검증 별도');
}
function updateMasterProgress(percent, message) {
  $('masterProgressBar').style.width = percent + '%';
  $('masterProgressPercent').textContent = percent + '%';
  $('masterProgressStatus').textContent = message;
  $('navPipelineBadge').textContent = message;
}
function invalidateReview() {
  auditRecord = undefined;
  $('candidateApproved').checked = false;
  $('outputStep4').value = '';
  setStepVisualState(4, 'idle');
  $('btnAppendTrainingDataset').disabled = true;
  refreshPromptsFromInputs();
}
function invalidateAll() {
  for (let i = 1; i <= 3; i++) setStepVisualState(i, 'idle', '원문 확인 필요');
  invalidateReview();
}
async function api(route, body = {}, { raw = false, key } = {}) {
  if (!localSession) throw Error('로컬 연결이 필요합니다. http://127.0.0.1:8766/studio 에서 열어주세요.');
  const headers = { 'Content-Type': 'application/json', 'X-Local-Token': localSession.token };
  if (key) headers['X-Provider-Key'] = key;
  const response = await fetch('/api/' + route, { method: 'POST', headers, body: JSON.stringify(body) });
  if (!response.ok) throw Error((await response.json()).error || 'Local API failed');
  return raw ? response.text() : response.json();
}
async function action(fn) {
  try { return await fn(); }
  catch (error) { showToast(error.message, 'error'); appendExecutionLog('실패: ' + error.message, 'text-rose-300'); $('localConnection').textContent = '작업 실패 · ' + error.message; }
}
function refreshApiStatusBadge() {
  const mode = $('executionMode').value;
  const text = mode === 'subscription' ? '구독 CLI · Codex 제작 / Claude 검수' : n8nUrl ? '로컬 n8n 연동 선택됨 · Ping으로 확인' : mode === 'cloud' ? '클라우드 생성 선택됨 · 전송 승인 필요' : '로컬 원문 검토';
  $('apiStatusLabel').textContent = text; $('engineModeTag').textContent = text;
  $('n8nConnStatusTag').textContent = n8nUrl ? '선택됨' : '미연결';
}
function lock(value) {
  document.querySelectorAll('input,textarea,select,.preset-btn,.run-step-btn,.pass-step-btn,#btnRunAllPipeline,#btnAppendTrainingDataset').forEach(el => {
    el.disabled = value;
  });
  if (!value) $('btnAppendTrainingDataset').disabled = !auditRecord;
}
async function generateStepOutput(step) {
  const packet = currentPacket();
  if (!packet.sanitized) throw Error('비밀정보·개인정보 제거 확인이 필요합니다.');
  if (!$('projectRequirements').value.trim()) throw Error('요구사항을 입력하세요.');
  if (step === 4) {
    const result = await api('audit', packet);
    if (result.status !== 'MODEL_REVIEW_ONLY' || !result.id || !result.review) throw Error('불완전한 로컬 검토 응답');
    if (JSON.stringify(currentPacket()) !== JSON.stringify(packet)) throw Error('검토 중 입력이 변경됐습니다.');
    auditRecord = { id: result.id, packet: JSON.stringify(packet) };
    return result.review;
  }
  if ($('executionMode').value !== 'cloud' || !$('cloudApproved').checked) throw Error('1~3단계 생성은 클라우드 모드와 명시적 전송 승인이 필요합니다. 이미 만든 원문은 직접 붙여 넣으세요.');
  const keys = [$('inputGeminiKey').value.trim(), $('inputOpenaiKey').value.trim(), $('inputClaudeKey').value.trim()];
  const models = cloudModels();
  const model = [models.gemini, models.codex, models.claude][step - 1];
  const result = await api('cloud', { ...packet, step, model, cloudApproved: true }, { key: keys[step - 1] });
  return result.text;
}
async function executeSingleStep(step) {
  if (step <= 3) {
    for (let next = step; next <= 3; next++) { $('outputStep' + next).value = ''; setStepVisualState(next, 'idle'); }
  }
  invalidateReview();
  setStepVisualState(step, 'running');
  try {
    $('outputStep' + step).value = await generateStepOutput(step);
    setStepVisualState(step, 'done', step === 4 ? '검토 의견 수신 · 실행 검증 아님' : '생성 응답 수신');
    refreshPromptsFromInputs();
  } catch (error) { setStepVisualState(step, 'error'); throw error; }
}
async function runSteps(step) {
  if (isPipelineRunning) throw Error('이미 실행 중입니다.');
  isPipelineRunning = true; lock(true);
  const started = performance.now();
  try {
    if ($('executionMode').value === 'subscription' && (!step || step < 4)) {
      if (step) throw Error('구독 CLI 모드는 선택한 모드 실행 버튼으로 전체 공정을 실행하세요.');
      if (!$('studioSanitized').checked || !$('executionApproved').checked) throw Error('민감정보 제거 및 구독 CLI 전송·코드 실행 승인이 필요합니다.');
      if (!$('projectRequirements').value.trim()) throw Error('요구사항을 입력하세요.');
      const requestedPacket = JSON.stringify(currentPacket());
      const job = await api('subscription/start', { requirements: currentPacket().requirements, sanitized: true, cloudApproved: true, executionApproved: true });
      invalidateAll();
      appendExecutionLog('구독 작업 폴더: ' + job.id);
      let result;
      do {
        await new Promise(resolve => setTimeout(resolve, 1500));
        result = await api('subscription/status', { id: job.id });
        $('localConnection').textContent = result.stage;
      } while (result.state === 'running');
      if (result.state !== 'done') throw Error(result.error || '구독 작업 실패');
      if (requestedPacket !== JSON.stringify(currentPacket())) throw Error('구독 작업 중 원문이 변경됐습니다. 작업 폴더의 산출물을 확인하세요.');
      ['design', 'code', 'manual'].forEach((field, i) => { $('outputStep' + (i + 1)).value = result.packet[field]; setStepVisualState(i + 1, 'done', i === 2 ? 'Claude 검수·테스트 확인' : 'Codex 제작·테스트 확인'); });
      appendExecutionLog('산출물 및 검증 기록: ' + result.directory);
      refreshPromptsFromInputs();
      await executeSingleStep(4);
    }
    else if (step) await executeSingleStep(step);
    else if (n8nUrl) {
      invalidateReview();
      const before = JSON.stringify(currentPacket());
      const data = await api('n8n', { url: n8nUrl, packet: { ...currentPacket(), mode: $('executionMode').value, cloudApproved: $('cloudApproved').checked, models: cloudModels(), confirmCandidate: false } });
      if (before !== JSON.stringify(currentPacket())) throw Error('n8n 실행 중 원문이 변경됐습니다.');
      [data.step1, data.step2, data.step3, data.step4].forEach((text, i) => { $('outputStep' + (i + 1)).value = text; setStepVisualState(i + 1, 'done', i === 3 ? '로컬 검토 의견 수신' : '원문 수신'); });
      auditRecord = { id: data.id, packet: JSON.stringify(currentPacket()) };
      refreshPromptsFromInputs();
    } else if ($('executionMode').value === 'local') {
      await executeSingleStep(4);
      for (let i = 1; i <= 3; i++) setStepVisualState(i, 'done', '사용자 제공 원문');
    } else {
      if (!$('cloudApproved').checked || !$('studioSanitized').checked) throw Error('민감정보 제거와 클라우드 전송 승인이 필요합니다.');
      if (Object.values(cloudModels()).some(model => !model) || ['inputGeminiKey', 'inputOpenaiKey', 'inputClaudeKey'].some(id => !$(id).value.trim())) throw Error('세 공급자의 모델 ID와 API 키를 모두 설정하세요.');
      for (let i = 1; i <= 4; i++) await executeSingleStep(i);
    }
    $('localConnection').textContent = '처리 완료 · 모델 의견이며 테스트 통과·학습 완료가 아닙니다.';
  } catch (error) {
    auditRecord = undefined;
    setStepVisualState(step || 4, 'error');
    throw error;
  } finally {
    isPipelineRunning = false; lock(false);
    $('pipelineElapsed').textContent = ((performance.now() - started) / 1000).toFixed(1) + '초';
  }
}
async function updateDatasetStatus() {
  const data = await api('dataset-status');
  $('datasetCountBadge').textContent = '미검증 후보: ' + data.count + '건';
  $('localTrainingJsonlBox').value = '로컬 data/candidates.jsonl: ' + data.count + '건\nUNVERIFIED_CANDIDATE · training_approved=false\n후보 저장은 학습이 아닙니다. Modelfile도 프롬프트 설정만 포함합니다.';
}
function on(id, fn) { $(id).addEventListener('click', () => action(fn)); }
function trackerAdd(name, track, unitPrice, count) {
  if (!name.trim()) throw Error('프로젝트 이름이 필요합니다.');
  trackerProjects.unshift({ id: 'proj-' + crypto.randomUUID(), name, track, stage: 'gemini', unitPrice: Math.max(1, unitPrice || 1), count: Math.max(1, count || 1) });
  renderTrackerBoard();
}
window.addEventListener('DOMContentLoaded', () => {
  // Remove old persistent key values without reading them into memory.
  for (const key of ['tri_ai_gemini_key', 'tri_ai_openai_key', 'tri_ai_claude_key']) {
    try { localStorage.removeItem(key); } catch (_) { /* restricted file origin */ }
  }
  refreshPromptsFromInputs(); renderTrackerBoard(); updateTimerUI(); refreshApiStatusBadge();
  $('btnAppendTrainingDataset').disabled = true;
  $('n8nWorkflowJsonBox').value = JSON.stringify(Pipeline.buildWorkflow(), null, 2);
  $('pythonOrchestratorCode').value = pythonExport;
  document.querySelectorAll('.nav-tab-btn').forEach(btn => btn.onclick = () => switchTab(btn.dataset.tab));
  on('btnOpenSettingsQuick', () => switchTab('settings')); on('btnJumpToN8nHub', () => switchTab('n8n'));
  for (const id of ['projectTitle', 'projectRequirements', 'deliveryFormat', 'outputStep1', 'outputStep2', 'outputStep3']) $(id).addEventListener('input', invalidateAll);
  $('studioSanitized').addEventListener('change', invalidateReview);
  $('executionMode').addEventListener('change', () => { $('cloudApproved').checked = false; $('executionApproved').checked = false; invalidateAll(); refreshApiStatusBadge(); });
  document.querySelectorAll('.run-step-btn').forEach(btn => btn.onclick = () => action(() => runSteps(Number(btn.dataset.runStep))));
  document.querySelectorAll('.pass-step-btn').forEach(btn => btn.onclick = () => { refreshPromptsFromInputs(); showToast('다음 단계 프롬프트에 원문을 반영했습니다. 실행은 별도 버튼으로 선택하세요.'); });
  on('btnRunAllPipeline', () => runSteps());
  on('btnCompletePipeline', () => {
    if (!auditRecord || auditRecord.packet !== JSON.stringify(currentPacket())) throw Error('현재 원문의 로컬 검토가 먼저 필요합니다.');
    appendExecutionLog('사용자가 모델 검토 의견을 확인했습니다. 실행 검증·학습 승인은 별도입니다.');
    showToast('검토 의견 확인을 기록했습니다.');
  });
  on('btnAppendTrainingDataset', async () => {
    if (!auditRecord || auditRecord.packet !== JSON.stringify(currentPacket())) throw Error('현재 원문을 다시 검토하세요.');
    if (!$('candidateApproved').checked) throw Error('검토 후 미검증 후보 저장 확인이 필요합니다.');
    const result = await api('candidate', { ...currentPacket(), id: auditRecord.id, confirmCandidate: true });
    $('candidateApproved').checked = false;
    await updateDatasetStatus(); showToast(result.duplicate ? '중복 후보는 추가하지 않았습니다.' : '미검증 후보를 로컬 디스크에 저장했습니다.');
  });
  on('btnDownloadJsonlDataset', async () => downloadTextFile('unverified_candidates.jsonl', await api('export', {}, { raw: true })));
  on('btnDownloadOllamaModelfile', async () => downloadTextFile('Modelfile', await api('modelfile', {}, { raw: true })));
  on('btnDownloadPacket', () => downloadTextFile('artifacts.json', JSON.stringify(currentPacket(), null, 2)));
  on('btnDownloadOrchestratorPy', () => downloadTextFile('multi_ai_runner.py', pythonExport));
  on('btnDownloadN8nJson', () => downloadTextFile('tri_ai_n8n_workflow.json', JSON.stringify(Pipeline.buildWorkflow(), null, 2)));
  on('btnSaveN8nWebhook', () => { n8nUrl = Pipeline.webhookUrl($('inputN8nWebhookUrl').value.trim()); $('n8nTestResultBox').textContent = '선택한 로컬 주소: ' + n8nUrl; refreshApiStatusBadge(); });
  on('btnTestN8nWebhook', async () => { const url = Pipeline.webhookUrl($('inputN8nWebhookUrl').value.trim()); await api('n8n', { url, packet: { ping: true } }); $('n8nTestResultBox').textContent = 'Ping 성공 · 모델 미호출'; });
  on('btnClearN8nWebhook', () => { n8nUrl = ''; $('inputN8nWebhookUrl').value = ''; $('n8nTestResultBox').textContent = '미연결'; refreshApiStatusBadge(); });
  on('btnClearApiKeys', () => { for (const id of ['inputGeminiKey', 'inputOpenaiKey', 'inputClaudeKey']) $(id).value = ''; $('cloudApproved').checked = false; showToast('현재 탭의 API 키를 지웠습니다.'); });
  document.querySelectorAll('.copy-btn').forEach(btn => btn.onclick = () => copyTextToClipboard($(btn.dataset.copyTarget).value));
  on('btnDownloadStep2Py', () => downloadTextFile('implementation.txt', $('outputStep2').value));
  on('btnDownloadStep3Md', () => downloadTextFile('manual.md', $('outputStep3').value));
  on('btnDownloadAllBundle', () => downloadTextFile('pipeline_bundle.md', [1, 2, 3, 4].map(n => '# STEP ' + n + '\n' + $('outputStep' + n).value).join('\n\n')));
  on('btnClearLog', () => { $('executionLogBox').textContent = '[로그 초기화됨]'; });
  document.querySelectorAll('.preset-btn').forEach(btn => btn.onclick = () => {
    const p = PRESETS[btn.dataset.preset]; $('projectTitle').value = p.title; $('deliveryFormat').value = p.format; $('projectPrice').value = p.price; $('projectRequirements').value = p.requirements;
    for (let i = 1; i <= 3; i++) $('outputStep' + i).value = '';
    invalidateAll();
  });
  on('btnAddProjectToTracker', () => { trackerAdd($('projectTitle').value, 'freelance', Number($('projectPrice').value), 1); switchTab('tracker'); });
  on('btnCreateProjectCard', () => { trackerAdd($('newProjName').value, $('newProjTrack').value, Number($('newProjUnitPrice').value), Number($('newProjCount').value)); $('newProjName').value = ''; });
  document.querySelectorAll('.tracker-filter-btn').forEach(btn => btn.onclick = () => { currentTrackerFilter = btn.dataset.filter; renderTrackerBoard(); });
  $('trackerCardsGrid').onclick = event => {
    const btn = event.target.closest('button'); if (!btn) return;
    const id = btn.dataset.stageId || btn.dataset.cntId || btn.dataset.delId;
    const item = trackerProjects.find(p => p.id === id); if (!item) return;
    if (btn.dataset.stageVal) item.stage = btn.dataset.stageVal;
    if (btn.dataset.cntDelta) item.count = Math.max(1, item.count + Number(btn.dataset.cntDelta));
    if (btn.dataset.delId) trackerProjects = trackerProjects.filter(p => p.id !== id);
    renderTrackerBoard();
  };
  on('btnToggleTimer', () => {
    if (timerIntervalId) { clearInterval(timerIntervalId); timerIntervalId = null; $('btnToggleTimer').textContent = '재개'; }
    else { timerIntervalId = setInterval(() => { timerSecondsLeft = Math.max(0, timerSecondsLeft - 1); updateTimerUI(); if (!timerSecondsLeft) { clearInterval(timerIntervalId); timerIntervalId = null; } }, 1000); $('btnToggleTimer').textContent = '일시정지'; }
    updateTimerUI();
  });
  on('btnResetTimer', () => { clearInterval(timerIntervalId); timerIntervalId = null; timerSecondsLeft = 10800; $('btnToggleTimer').textContent = '시작'; updateTimerUI(); });
  action(async () => {
    if (location.origin !== 'http://127.0.0.1:8766') {
      $('localConnection').textContent = '로컬 서버를 실행한 뒤 아래 주소에서 사용하세요. 원문을 외부로 전송하지 않았습니다. ';
      const link = document.createElement('a'); link.href = 'http://127.0.0.1:8766/studio'; link.textContent = '로컬 스튜디오 열기'; $('localConnection').appendChild(link);
      return;
    }
    const response = await fetch('/api/session'); if (!response.ok) throw Error('Local session unavailable');
    localSession = await response.json();
    const py = await fetch('/multi_ai_runner.py'); if (!py.ok) throw Error('Python export unavailable');
    pythonExport = await py.text(); $('pythonOrchestratorCode').value = pythonExport;
    await updateDatasetStatus();
    const status = await api('status'); $('localConnection').textContent = '로컬 연결 확인 · ' + status.model + ' · 자동 실행 없음';
  });
});
