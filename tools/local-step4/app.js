let token;
let auditId;
const fields = ['requirements', 'design', 'code', 'manual'];
const el = id => document.getElementById(id);
const packet = () => Object.fromEntries([...fields.map(key => [key, el(key).value]), ['sanitized', el('sanitized').checked]]);
async function api(route, body = {}, raw = false) {
  const response = await fetch('/api/' + route, { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Local-Token': token }, body: JSON.stringify(body) });
  if (!response.ok) throw Error((await response.json()).error);
  return raw ? response.text() : response.json();
}
async function action(fn) {
  try { await fn(); } catch (error) { el('status').textContent = '실패 · ' + error.message; }
}
async function connect() {
  const status = await api('status');
  el('status').textContent = '로컬 연결 확인 · ' + status.model + ' · 입력 내용은 자동 저장되지 않습니다.';
}
function invalidate() { auditId = undefined; el('save').disabled = true; el('confirmCandidate').checked = false; el('review').textContent = '입력이 변경되었습니다. 다시 검토하세요.'; }
fields.forEach(key => el(key).addEventListener('input', invalidate));
el('audit').onclick = () => action(async () => {
  invalidate();
  const submitted = packet();
  el('audit').disabled = true;
  el('status').textContent = '로컬 모델 검토 중… 최대 180초';
  try {
    const result = await api('audit', submitted);
    if (JSON.stringify(packet()) !== JSON.stringify(submitted)) throw Error('검토 도중 입력이 변경됐습니다. 다시 검토하세요.');
    auditId = result.id;
    el('review').textContent = result.review;
    el('save').disabled = false;
    el('status').textContent = '모델 검토 응답 수신 · 실행 검증 및 학습 미수행';
  } finally { el('audit').disabled = false; }
});
el('connect').onclick = () => action(connect);
el('save').onclick = () => action(async () => {
  const result = await api('candidate', { ...packet(), id: auditId, confirmCandidate: el('confirmCandidate').checked });
  el('status').textContent = (result.duplicate ? '중복 저장 생략' : '미검증 후보 저장 완료') + ' · 누적 ' + result.count + '건';
});
async function download(route, name) {
  const text = await api(route, {}, true);
  const url = URL.createObjectURL(new Blob([text], { type: 'text/plain;charset=utf-8' }));
  const link = document.createElement('a'); link.href = url; link.download = name; link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
el('export').onclick = () => action(() => download('export', 'unverified_candidates.jsonl'));
el('modelfile').onclick = () => action(() => download('modelfile', 'Modelfile'));
action(async () => { token = (await (await fetch('/api/session')).json()).token; await connect(); });
