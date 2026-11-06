function escapeHTML(value) { return String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
    // Toast notification helper
    function showToast(message, type) {
      const container = document.getElementById('toastContainer');
      if (!container) return;
      const toast = document.createElement('div');
      const colorClass = type === 'error'
        ? 'bg-rose-600 border-rose-400 text-white'
        : type === 'amber'
          ? 'bg-amber-500 border-amber-300 text-slate-950 font-semibold'
          : 'bg-slate-800 border-sky-500/50 text-white';
      toast.className = 'px-4 py-2.5 rounded-xl border shadow-xl text-xs transition-all duration-300 pointer-events-auto ' + colorClass;
      toast.textContent = message;
      container.appendChild(toast);
      setTimeout(function() {
        toast.style.opacity = '0';
        setTimeout(function() {
          if (toast.parentNode) toast.parentNode.removeChild(toast);
        }, 300);
      }, 2800);
    }

    // Copy to clipboard helper with fallback
    function copyTextToClipboard(text, label) {
      if (!text || !text.trim()) {
        showToast('복사할 내용이 아직 없습니다.', 'error');
        return;
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function() {
          showToast((label || '텍스트') + '가 클립보드에 복사되었습니다!');
        }).catch(function() {
          fallbackCopy(text, label);
        });
      } else {
        fallbackCopy(text, label);
      }
    }

    function fallbackCopy(text, label) {
      const temp = document.createElement('textarea');
      temp.value = text;
      temp.style.position = 'fixed';
      temp.style.left = '-9999px';
      document.body.appendChild(temp);
      temp.select();
      try {
        document.execCommand('copy');
        showToast((label || '텍스트') + '가 클립보드에 복사되었습니다!');
      } catch (e) {
        showToast('복사에 실패했습니다. 직접 선택해 복사해주세요.', 'error');
      }
      document.body.removeChild(temp);
    }

    // Download file helper
    function downloadTextFile(filename, content) {
      if (!content || !content.trim()) {
        showToast('저장할 내용이 비어 있습니다. 먼저 파이프라인을 실행해주세요.', 'error');
        return;
      }
      const blob = new Blob([content], { type: 'text/plain;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(function() { URL.revokeObjectURL(url); }, 1000);
      showToast(filename + ' 파일 다운로드가 시작되었습니다!');
    }

    // Presets Data
    const PRESETS = {
      news: {
        title: '키워드 뉴스 자동 수집 및 엑셀/구글시트 요약 생성기',
        format: 'exe',
        price: 40,
        requirements: '사용자가 입력한 검색 키워드(최대 5개)로 최신 뉴스 기사 제목, 링크, 본문 요약을 30건씩 수집한 뒤, 중복 기사를 제거하고 핵심 시사점 3줄 요약과 함께 엑셀(.xlsx) 파일로 저장하는 데스크톱 프로그램. 비개발자 고객이 버튼 하나만 누르면 작동해야 함.'
      },
      review: {
        title: '이커머스 쇼핑몰 리뷰 엑셀 취합 및 AI 감성·키워드 분류기',
        format: 'exe',
        price: 45,
        requirements: '스마트스토어 및 쿠팡에서 다운로드한 고객 리뷰 CSV/엑셀 파일을 불러와 긍정/부정/불만 사유(배송, 품질, 가격, CS)로 자동 분류하고, 불만 고객 맞춤형 답변 초안을 생성해 새 엑셀 시트로 저장하는 프로그램.'
      },
      pdf: {
        title: '대량 PDF 거래명세서·계약서 핵심 항목 추출 및 엑셀 변환기',
        format: 'exe',
        price: 50,
        requirements: '폴더 안에 들어있는 수십 개의 PDF 청구서/계약서 파일을 한 번에 읽어들여 거래처명, 날짜, 합계 금액, 특약사항만 정확히 추출한 뒤 하나의 마스터 엑셀 표로 정리해주는 무설치 실행 프로그램.'
      }
    };

    // Initial Tracker Projects State
    let trackerProjects = [];

    let currentTrackerFilter = 'all';

    // 3-Hour Daily Timer State
    let timerSecondsLeft = 3 * 3600;
    let timerIntervalId = null;

    function formatHMS(totalSec) {
      const h = Math.floor(totalSec / 3600);
      const m = Math.floor((totalSec % 3600) / 60);
      const s = totalSec % 60;
      return [h, m, s].map(function(v) { return String(v).padStart(2, '0'); }).join(':');
    }

    function updateTimerUI() {
      const disp = document.getElementById('timerDisplay');
      const badge = document.getElementById('timerPhaseBadge');
      if (disp) disp.textContent = formatHMS(timerSecondsLeft);
      const elapsedMinutes = Math.floor((10800 - timerSecondsLeft) / 60);
      if (badge) {
        if (!timerIntervalId && timerSecondsLeft === 10800) {
          badge.textContent = '대기';
          badge.className = 'text-[10px] px-1.5 py-0.5 rounded bg-slate-700 text-slate-300';
        } else if (elapsedMinutes < 30) {
          badge.textContent = 'Gemini 기획 구간 (0~30분)';
          badge.className = 'text-[10px] px-1.5 py-0.5 rounded bg-sky-500/20 text-sky-300';
        } else if (elapsedMinutes < 120) {
          badge.textContent = 'Codex 개발 구간 (30~120분)';
          badge.className = 'text-[10px] px-1.5 py-0.5 rounded bg-emerald-500/20 text-emerald-300';
        } else {
          badge.textContent = 'Claude 문서화 구간 (120~180분)';
          badge.className = 'text-[10px] px-1.5 py-0.5 rounded bg-amber-500/20 text-amber-300';
        }
      }
    }

    // Log append helper
    function appendExecutionLog(msg, colorClass) {
      const box = document.getElementById('executionLogBox');
      if (!box) return;
      const now = new Date();
      const timeStr = [now.getHours(), now.getMinutes(), now.getSeconds()]
        .map(function(n) { return String(n).padStart(2, '0'); }).join(':');
      const line = document.createElement('div');
      line.className = colorClass || 'text-slate-300';
      line.textContent = '[' + timeStr + '] ' + msg;
      box.appendChild(line);
      box.scrollTop = box.scrollHeight;
    }

    // Render Tracker Cards & Revenue KPIs
    function renderTrackerBoard() {
      const grid = document.getElementById('trackerCardsGrid');
      if (!grid) return;

      let freelanceSum = 0;
      let templateSum = 0;
      const stageCounts = { gemini: 0, codex: 0, claude: 0, done: 0 };

      trackerProjects.forEach(function(p) {
        const subTotal = p.unitPrice * p.count;
        if (p.track === 'freelance') freelanceSum += subTotal;
        else templateSum += subTotal;
        if (stageCounts[p.stage] !== undefined) stageCounts[p.stage] += 1;
      });

      const totalRev = freelanceSum + templateSum;
      const pct = Math.min(100, Math.round((totalRev / 300) * 100));

      // Update Header & KPIs
      document.getElementById('headerRevenueText').textContent = totalRev + '만 / 300만 (' + pct + '%)';
      document.getElementById('headerRevenueBar').style.width = pct + '%';
      document.getElementById('navTrackerCount').textContent = trackerProjects.length + '건';

      document.getElementById('kpiTotalRevenue').textContent = totalRev + '만 원';
      document.getElementById('kpiPercentText').textContent = pct + '%';
      document.getElementById('kpiFreelanceRevenue').textContent = freelanceSum + '만 원';
      document.getElementById('kpiTemplateRevenue').textContent = templateSum + '만 원';
      document.getElementById('kpiStageSummary').textContent =
        '기획 ' + stageCounts.gemini + ' · 개발 ' + stageCounts.codex + ' · 문서 ' + stageCounts.claude + ' · 완료 ' + stageCounts.done;

      const filtered = trackerProjects.filter(function(p) {
        if (currentTrackerFilter === 'all') return true;
        if (currentTrackerFilter === 'done') return p.stage === 'done';
        return p.track === currentTrackerFilter;
      });

      grid.innerHTML = '';

      const stageMeta = {
        gemini: { label: '1단계: Gemini 기획 중', pct: 25, badgeClass: 'bg-sky-500/20 text-sky-300 border-sky-500/30' },
        codex: { label: '2단계: Codex 구현 중', pct: 55, badgeClass: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/30' },
        claude: { label: '3단계: Claude 패키징 중', pct: 80, badgeClass: 'bg-amber-500/20 text-amber-300 border-amber-500/30' },
        done: { label: '납품 · 출시 완료 ✓', pct: 100, badgeClass: 'bg-indigo-500/20 text-indigo-300 border-indigo-500/30' }
      };

      filtered.forEach(function(proj) {
        const meta = stageMeta[proj.stage] || stageMeta.gemini;
        const totalAmount = proj.unitPrice * proj.count;
        const trackBadge = proj.track === 'freelance'
          ? '<span class="text-[11px] px-2 py-0.5 rounded bg-sky-950 text-sky-300 border border-sky-800">트랙 1: 외주</span>'
          : '<span class="text-[11px] px-2 py-0.5 rounded bg-amber-950 text-amber-300 border border-amber-800">트랙 2: 템플릿</span>';

        const card = document.createElement('div');
        card.className = 'bg-slate-900 border border-slate-800 rounded-2xl p-4 flex flex-col justify-between gap-3 shadow';
        card.innerHTML = [
          '<div>',
          '  <div class="flex items-center justify-between gap-2 mb-2">',
          '    <div class="flex items-center gap-2">' + trackBadge,
          '      <span class="text-[11px] px-2 py-0.5 rounded border ' + meta.badgeClass + '">' + meta.label + '</span>',
          '    </div>',
          '    <button type="button" data-del-id="' + proj.id + '" class="del-proj-btn text-xs text-slate-500 hover:text-rose-400">삭제</button>',
          '  </div>',
          '  <h3 class="text-sm font-bold text-white">' + escapeHTML(proj.name) + '</h3>',
          '  <div class="mt-3">',
          '    <div class="flex items-center justify-between text-xs text-slate-400 mb-1">',
          '      <span>작업 진행률</span>',
          '      <span class="font-bold text-slate-200">' + meta.pct + '%</span>',
          '    </div>',
          '    <div class="w-full h-2 bg-slate-950 rounded-full overflow-hidden">',
          '      <div class="h-full bg-gradient-to-r from-sky-500 via-emerald-400 to-amber-400 transition-all duration-300" style="width: ' + meta.pct + '%"></div>',
          '    </div>',
          '  </div>',
          '</div>',
          '<div class="pt-3 border-t border-slate-800 flex flex-wrap items-center justify-between gap-2">',
          '  <div class="flex items-center gap-1">',
          '    <button type="button" data-stage-id="' + proj.id + '" data-stage-val="gemini" class="stage-btn px-2 py-1 rounded text-[11px] ' + (proj.stage === 'gemini' ? 'bg-sky-600 text-white font-bold' : 'bg-slate-800 text-slate-400 hover:text-white') + '">1.Gemini</button>',
          '    <button type="button" data-stage-id="' + proj.id + '" data-stage-val="codex" class="stage-btn px-2 py-1 rounded text-[11px] ' + (proj.stage === 'codex' ? 'bg-emerald-600 text-white font-bold' : 'bg-slate-800 text-slate-400 hover:text-white') + '">2.Codex</button>',
          '    <button type="button" data-stage-id="' + proj.id + '" data-stage-val="claude" class="stage-btn px-2 py-1 rounded text-[11px] ' + (proj.stage === 'claude' ? 'bg-amber-500 text-slate-950 font-bold' : 'bg-slate-800 text-slate-400 hover:text-white') + '">3.Claude</button>',
          '    <button type="button" data-stage-id="' + proj.id + '" data-stage-val="done" class="stage-btn px-2 py-1 rounded text-[11px] ' + (proj.stage === 'done' ? 'bg-indigo-600 text-white font-bold' : 'bg-slate-800 text-slate-400 hover:text-white') + '">완료</button>',
          '  </div>',
          '  <div class="flex items-center gap-2">',
          '    <span class="text-xs text-slate-400">' + proj.unitPrice + '만 × ' + proj.count + '건 = <strong class="text-white text-sm">' + totalAmount + '만 원</strong></span>',
          '    <button type="button" data-cnt-id="' + proj.id + '" data-cnt-delta="-1" class="cnt-btn w-6 h-6 rounded bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-bold">-</button>',
          '    <button type="button" data-cnt-id="' + proj.id + '" data-cnt-delta="1" class="cnt-btn w-6 h-6 rounded bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-bold">+</button>',
          '  </div>',
          '</div>'
        ].join('\n');
        grid.appendChild(card);
      });
    }

    // Tab switching
    function switchTab(tabId) {
      const sections = ['pipeline', 'tracker', 'python', 'n8n', 'settings'];
      sections.forEach(function(id) {
        const el = document.getElementById('tab-' + id);
        if (el) {
          if (id === tabId) el.classList.remove('hidden');
          else el.classList.add('hidden');
        }
      });

      document.querySelectorAll('.nav-tab-btn').forEach(function(btn) {
        const active = btn.getAttribute('data-tab') === tabId;
        btn.className = active
          ? 'nav-tab-btn px-4 py-2.5 text-xs sm:text-sm font-semibold border-b-2 border-sky-400 text-sky-400 whitespace-nowrap transition flex items-center gap-2'
          : 'nav-tab-btn px-4 py-2.5 text-xs sm:text-sm font-medium border-b-2 border-transparent text-slate-400 hover:text-slate-200 whitespace-nowrap transition flex items-center gap-2';
      });
    }

