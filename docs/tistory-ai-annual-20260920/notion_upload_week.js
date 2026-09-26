// Executed by functions.exec with its tools/load/text globals, not by a shell.
const base = 'C:/AleFrontier/docs/tistory-ai-annual-20260920';
for (const week of load('uploadWeeks')) {
  if (!Number.isInteger(week) || week < 1 || week > 53) throw Error('Invalid week');
  const count = week === 53 ? 2 : 14;
  const endDay = Math.min(365, week * 7);
  const suffix = String(week).padStart(2, '0');
  const file = `${base}/manuscript-notion-receipts-w${suffix}.json`;
  const info = await tools.exec_command({cmd: `python -X utf8 -c "import json; from pathlib import Path; b=Path('docs/tistory-ai-annual-20260920'); r=b/'manuscript-notion-receipts-w${suffix}.json'; parents=json.loads((b/'notion-receipts.json').read_text(encoding='utf-8'))['pages']; print(json.dumps({'parent':parents[min(12,(${week}-1)//4)]['id'],'receipt':json.loads(r.read_text(encoding='utf-8')) if r.exists() else None},ensure_ascii=False))"`, max_output_tokens: 6500});
  if (info.exit_code !== 0) throw Error(info.output);
  const data = JSON.parse(info.output);
  let receipt = data.receipt;
  async function event(kind, summary, evidence) {
    // All interpolated values originate in this script or Notion receipt URLs.
    const detail = evidence ? ` -Evidence '${evidence.replace(/'/g, "''")}'` : '';
    const result = await tools.exec_command({cmd: `& scripts/log_obsidian_event.ps1 -Event ${kind} -Task '티스토리 AI 730편 본문' -Summary 'W${week} ${summary}'${detail}`, max_output_tokens: 100});
    if (result.exit_code !== 0) throw Error(result.output);
  }
  async function persist(previous, next) {
    const patch = previous ? `*** Update File: ${file}\n@@\n-${JSON.stringify(previous, null, 2).replace(/\n/g, '\n-')}\n+${JSON.stringify(next, null, 2).replace(/\n/g, '\n+')}` : `*** Add File: ${file}\n+${JSON.stringify(next, null, 2).replace(/\n/g, '\n+')}`;
    const result = await tools.apply_patch(`*** Begin Patch\n${patch}\n*** End Patch`);
    await tools.exec_command({cmd: `& scripts/log_obsidian_event.ps1 -Event MODIFIED -Task '티스토리 AI 730편 본문' -Summary 'W${week} Notion 영수증 갱신' -Artifact '${file}'`, max_output_tokens: 100});
  }
  if (!receipt) {
    // Reconcile a previous ambiguous create before attempting a new hub.
    const parentResult = await tools.mcp__codex_apps__notion_fetch({id: data.parent});
    if (parentResult.isError) throw Error(JSON.stringify(parentResult));
    const parentValue = JSON.parse(parentResult.content[0].text);
    if (parentValue.truncated) throw Error('Parent content truncated; cannot safely reconcile hub');
    const parentText = parentValue.text;
    const existing = parentText.match(new RegExp('<page url="([^"]+)">W' + week + ' 본문 원고[^<]*</page>'));
    let hub;
    if (existing) {
      hub = {id: existing[1].match(/[a-f0-9]{32}/)[0], url: existing[1], properties: {title: `W${week} 본문 원고`}};
    } else {
      await event('UPLOAD_ATTEMPTED', '본문 묶음 생성 시도');
      const result = await tools.mcp__codex_apps__notion_notion_create_pages({parent: {page_id: data.parent}, pages: [{properties: {title: `W${week} 본문 원고 · Day${(week-1)*7+1}~${endDay} · 티스토리 ${count}편`}, content: `한국어 티스토리 본문 초안 ${count}편입니다. 개념·실습·Q&A·정리·게시 설정을 제공합니다. 필수 분량과 구조를 검사했으며 실제 실행과 설계 예제를 원고별로 구분했습니다. 실제 티스토리 발행 완료 기록은 아닙니다.`}]});
      if (result.isError) throw Error(`Hub create uncertain; reconcile on retry: ${JSON.stringify(result)}`);
      hub = JSON.parse(result.content[0].text).pages[0];
    }
    receipt = {hub, pages: []};
    await persist(null, receipt);
    await event('UPLOADED', '묶음 저장 확인', hub.url);
  }
  if (receipt.pages.length && receipt.pages.length % 2) throw Error('Odd receipt count: inspect partial create manually');
  for (let offset = receipt.pages.length; offset < count; offset += 2) {
    const input = await tools.exec_command({cmd: `python -X utf8 -c "import json; p=json.load(open('docs/tistory-ai-annual-20260920/notion-manuscripts.json',encoding='utf-8')); a=[x for x in p if ${(week-1)*7+1}<=int(x['properties']['title'][4:7])<=${week*7}]; print(json.dumps(a[${offset}:${offset+2}],ensure_ascii=False))"`, max_output_tokens: 10000});
    if (input.exit_code !== 0) throw Error(input.output);
    const payload = JSON.parse(input.output);
    if (payload.length !== 2) throw Error('Week is not fully packaged');
    // A timeout may have created pages even if no receipt was returned.
    const fetched = await tools.mcp__codex_apps__notion_fetch({id: receipt.hub.id});
    if (fetched.isError) throw Error(JSON.stringify(fetched));
    const hubValue = JSON.parse(fetched.content[0].text);
    if (hubValue.truncated) throw Error('Hub content truncated; cannot safely reconcile articles');
    const hubText = hubValue.text;
    const recovered = payload.map(p => {
      const articleId = p.properties.title.match(/AI-D\d{3}-[12]/)[0];
      const match = hubText.match(new RegExp('<page url="([^"]+)">' + articleId + '[^<]*</page>'));
      return match ? {id: match[1].match(/[a-f0-9]{32}/)[0], url: match[1], properties: p.properties} : null;
    });
    if (recovered.some(Boolean) && !recovered.every(Boolean)) throw Error('Partial batch exists; inspect before retry');
    let newPages;
    if (recovered.every(Boolean)) {
      newPages = recovered;
    } else {
      await event('UPLOAD_ATTEMPTED', '본문 2편 저장 시도');
      const result = await tools.mcp__codex_apps__notion_notion_create_pages({parent: {page_id: receipt.hub.id}, pages: payload});
      if (result.isError) throw Error(`Article create uncertain; reconcile on retry: ${JSON.stringify(result)}`);
      newPages = JSON.parse(result.content[0].text).pages;
    }
    const next = {...receipt, pages: receipt.pages.concat(newPages)};
    await persist(receipt, next);
    receipt = next;
    await event('UPLOADED', '본문 저장 확인', newPages.map(p => p.url).join(' '));
  }
  const checks = await Promise.allSettled(receipt.pages.map(async page => {
    const result = await tools.mcp__codex_apps__notion_fetch({id: page.id});
    if (result.isError) throw Error(JSON.stringify(result));
    const value = JSON.parse(result.content[0].text);
    return {id: page.id, qa: (value.text.match(/### Q[123]\./g) || []).length,
      exercise: value.text.includes('## 실습:'), settings: value.text.includes('## 게시 설정'),
      conclusion: value.text.includes('## 정리:'), truncated: value.truncated ?? false};
  }));
  const readback = checks.map(r => r.status === 'fulfilled' ? r.value : {error: String(r.reason)});
  const passed = readback.every(r => r.qa === 3 && r.exercise && r.settings && r.conclusion && !r.truncated);
  await persist(receipt, {...receipt, readback});
  await event(passed ? 'VERIFIED' : 'VERIFY_FAILED', 'Notion 재조회', `${count} pages; passed=${passed}`);
  text({week, pages: count, readbackPassed: passed, url: receipt.hub.url});
}
