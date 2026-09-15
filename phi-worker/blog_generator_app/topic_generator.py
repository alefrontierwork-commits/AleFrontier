# ============================================================
# 주제 자동 생성기
# 기능 1: Claude CLI 우선, 실패 시 Codex CLI로 카테고리 + 플랫폼별 주제 생성 (플랫폼별 분리)
# 기능 2: Google Trends (한국) 실시간 인기 키워드 수집
# 기능 3: 중복 체크 후 topic_pool.json에 저장
#
# topic_pool.json 구조:
#   { "카테고리": { "네이버": [...], "티스토리": [...], "블로그스팟": [...] } }
# ============================================================

import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

# Windows에서 서브프로세스 콘솔 창 숨기기
_CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0

from blog_generator import CATEGORIES
from content_strategy import LEVEL_NAMES
from duplicate_checker import is_duplicate

POOL_PATH = Path(__file__).resolve().parent / "topic_pool.json"
PLATFORMS = ["네이버", "티스토리", "블로그스팟", "워드프레스"]
LEVELS = LEVEL_NAMES  # ["초보", "중급", "고급", "초고급"]

LEVEL_TOPIC_RULES = {
    "초보": """독자 수준: 이 도구/기능을 처음 써보는 사람.
허용: 기본 사용법, 첫 설정, "~란 무엇인가", 단일 기능 하나의 사용법·오류 해결.
금지: 여러 기능을 조합하는 주제, 자동화, API/코드, 아키텍처, 운영, 성능·보안 비교.
예시: "노션 페이지 만드는 방법, 처음 시작할 때 헷갈리는 것들 정리\"""",
    "중급": """독자 수준: 기본 사용법은 이미 아는 실무자.
허용: 2~3개 기능을 조합한 업무 시나리오, 트러블슈팅, 실무 비교, 생산성 팁.
금지: "처음 시작하는" 식의 입문 주제, API/자동화 시스템 구축, 운영·모니터링.
예시: "엑셀 피벗 테이블로 보고서를 자동화하는 방법\"""",
    "고급": """독자 수준: 숙련 실무자·개발자.
허용: API/코드/자동화 연동, 시스템 구축, 성능·비용·보안 트레이드오프, 아키텍처 선택.
금지: 단순 사용법·첫 설정 같은 입문 주제, 메뉴 클릭 안내.
예시: "파이썬 pandas로 엑셀 작업을 자동화하는 방법\"""",
    "초고급": """독자 수준: 전문가·포트폴리오/채용 대상 독자.
허용: 대규모 운영 사례, 모니터링/장애 대응, 아키텍처 설계, 조직 도입 전략, 비용/리스크 분석.
금지: 단일 기능 사용법, 초급용 오류 해결, 단순 자동화 튜토리얼.
예시: "사내 100명 규모 노션 워크스페이스 운영과 권한 설계 사례\"""",
}

# Google Trends 한국 RSS (신규 → 구 순으로 시도)
TRENDS_RSS_URLS = [
    "https://trends.google.com/trending/rss?geo=KR",
    "https://trends.google.com/trends/trendingsearches/daily/rss?geo=KR",
]

NAVER_TREND_URL = "https://datalab.naver.com/keyword/realtimeList.naver?groupCode=SERVICE"


# ══════════════════════════════════════════════════════════
# 플랫폼별 주제 생성 규칙
# ══════════════════════════════════════════════════════════

PLATFORM_TOPIC_RULES = {
    "네이버": """[네이버 특화 주제 규칙]
목표: 초보자가 지금 막힌 문제를 바로 해결하려고 검색하는 키워드

필수 제목 형식: "기능명 사용법, 문제 상황 해결 방법" — 쉼표(,)로 2파트 구성
올바른 예시:
- "엑셀 VLOOKUP 함수 사용법, 원하는 값이 안 나올 때 해결 방법"
- "엑셀 IF 함수 사용법, 조건에 따라 자동으로 결과 표시하기"
- "엑셀 피벗 테이블 처음 만드는 방법, 데이터 요약을 5분 만에 끝내기"
- "노션 페이지 만드는 방법, 처음 시작할 때 헷갈리는 것들 정리"
- "유니티 오브젝트 이동 안 될 때, 원인과 해결 방법 총정리"

추가 허용 패턴:
- "초보자도 쉽게 따라하는 ~ 사용법, 단계별 정리"
- "~ 오류 해결 방법, 왜 이런 오류가 나는지 원인부터 설명"
- "~ 안 될 때 확인해야 할 것들, 해결 순서 정리"

절대 금지: 비교형 제목, 영어 전용 제목, vs 형식, 쉼표 없는 단순 제목""",

    "티스토리": """[티스토리 특화 주제 규칙]
목표: 실무 심화·비교·자동화를 원하는 독자, 구글 SEO 최적화

필수 제목 형식: "A보다 B가 좋은 이유", "~로 ~하는 방법", "~를 자동화하는 방법"
올바른 예시:
- "엑셀 XLOOKUP이 VLOOKUP보다 좋은 이유와 실제 활용 예제"
- "엑셀 피벗 테이블로 보고서를 자동화하는 방법"
- "노션 데이터베이스로 업무를 자동화하는 방법"
- "유니티 애니메이션 시스템을 실무에서 제대로 활용하는 방법"
- "파이썬 pandas로 엑셀 작업을 자동화하는 방법"

추가 허용 패턴:
- "~와 ~를 함께 사용하는 방법"
- "~함수 중첩을 쉽게 만드는 방법과 실무 예제"
- "~으로 반복 작업을 줄이는 방법"

절대 금지: 쉼표 2파트 형식, 단순 사용법 나열, vs 비교형""",

    "블로그스팟": """[블로그스팟 특화 주제 규칙]
목표: 개념 이해·비교·선택 기준을 원하는 독자, 구글 Featured Snippet + AdSense 최적화

필수 제목 형식: "A vs B 차이점과 언제 사용해야 하는가", "~란 무엇인가"
올바른 예시:
- "Excel VLOOKUP vs XLOOKUP 차이점과 언제 사용해야 하는가"
- "Excel INDEX MATCH vs XLOOKUP 비교, 어떤 함수가 더 좋은가"
- "Notion vs Confluence: 어떤 협업 툴이 더 좋은가"
- "Unity vs Unreal Engine 차이점과 선택 기준"
- "Python pandas란 무엇이며 기존 엑셀과 무엇이 다른가"

추가 허용 패턴:
- "언제 ~를 사용해야 하는가"
- "~를 사용해야 하는 이유"
- "~의 장단점과 실무 선택 기준"

스타일: 영어 용어 그대로 사용 (한국어 번역 금지), 비교·개념·원리 중심
절대 금지: 한국어 구어체, 쉼표 2파트, 단순 사용법, 오류 해결형""",

    "워드프레스": """[워드프레스 특화 주제 규칙]
목표: 한 주제를 여러 편으로 잇는 시리즈 자산, 내부 링크로 묶이는 실습형 튜토리얼

필수 제목 형식: "[Day N] 실습 대상 — 산출물" 또는 "~ 실습으로 ~ 만들기"
올바른 예시:
- "[Day 1] PostgreSQL 설치, 샘플 DB 적재, psql 접속 확인"
- "[Day 4] JOIN (inner/left) 개념 + 쿼리 15개"
- "파이썬 pandas로 월별 매출 리포트 자동화하기"
- "노션 API로 발행 캘린더를 자동 갱신하는 방법"

추가 허용 패턴:
- "~ 단계별 실습, 검증까지"
- "~를 재현 가능한 환경으로 만드는 방법"

절대 금지: 시리즈로 이어지지 않는 단독 주제, 단발성 사용법 나열""",
}


# ══════════════════════════════════════════════════════════
# Google Trends 크롤링
# ══════════════════════════════════════════════════════════

def _parse_trends_xml(xml: str) -> list[str]:
    """RSS XML에서 키워드 추출"""
    titles = re.findall(r"<title><!\[CDATA\[(.*?)\]\]></title>", xml, re.DOTALL)
    if not titles:
        titles = re.findall(r"<title>(.*?)</title>", xml, re.DOTALL)
    keywords = [t.strip() for t in titles if len(t.strip()) > 1]
    keywords = [k for k in keywords if not any(x in k for x in
                ["Korea", "대한민국", "Google Trends", "Trending Searches"])]
    return keywords


def fetch_google_trends(max_items: int = 30) -> list[str]:
    """Google Trends 한국 실시간 인기 검색어 수집"""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "ko-KR,ko;q=0.9",
        "Accept": "application/rss+xml, application/xml, text/xml, */*",
    }
    for url in TRENDS_RSS_URLS:
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as resp:
                xml = resp.read().decode("utf-8", errors="ignore")
            keywords = _parse_trends_xml(xml)
            if keywords:
                return keywords[:max_items]
        except Exception as e:
            print(f"[Trends 시도 실패] {url} → {e}")
            continue
    print("[Trends] 구글 실패, 네이버 DataLab 시도 중...")
    return _fetch_naver_trends(max_items)


def _fetch_naver_trends(max_items: int = 20) -> list[str]:
    """네이버 DataLab 인기 검색어 수집 (폴백)"""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"
        ),
        "Referer": "https://datalab.naver.com/",
    }
    try:
        req = urllib.request.Request(NAVER_TREND_URL, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read().decode("utf-8", errors="ignore")
        keywords = re.findall(r'"keyword"\s*:\s*"([^"]+)"', data)
        if keywords:
            return keywords[:max_items]
    except Exception as e:
        print(f"[Naver Trends 오류] {e}")
    return []


# ══════════════════════════════════════════════════════════
# AI CLI로 주제 생성
# ══════════════════════════════════════════════════════════

def _call_claude(prompt: str, _log=None) -> str:
    """Claude CLI를 먼저 호출하고 실패하면 빈 문자열을 반환."""
    def _err(msg):
        if _log:
            _log(f"  [CLI 오류] {msg}\n", "err")
        print(f"[Claude CLI] {msg}")

    clean_env = {k: v for k, v in os.environ.items()
                 if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN",
                               "CLAUDE_API_KEY", "ANTHROPIC_BASE_URL")}
    cmd_variants = [
        ["claude", "--print", "--dangerously-skip-permissions"],
        ["claude", "-p", "--dangerously-skip-permissions"],
        ["claude", "--print"],
        ["claude", "-p"],
    ]

    for cmd in cmd_variants:
        try:
            result = subprocess.run(
                cmd,
                input=prompt,
                capture_output=True, text=True,
                encoding="utf-8", timeout=120,
                env=clean_env,
                creationflags=_CREATE_NO_WINDOW,
            )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            _err("Claude CLI 사용 불가 — Codex CLI로 대체")
            return ""
        except Exception as e:
            _err(str(e))
            return ""
    return ""


def _call_codex(prompt: str, _log=None) -> str:
    """Codex CLI 호출"""
    def _err(msg):
        if _log:
            _log(f"  [CLI 오류] {msg}\n", "err")
        print(f"[Codex CLI] {msg}")

    clean_env = os.environ.copy()

    output_path = Path(tempfile.gettempdir()) / f"topic_codex_{os.getpid()}.txt"
    # 프롬프트를 stdin으로 전달하고 최종 응답만 파일로 받음
    cmd_variants = [
        ["codex.cmd", "exec", "--skip-git-repo-check", "--color", "never", "-o", str(output_path), "-"],
        ["codex", "exec", "--skip-git-repo-check", "--color", "never", "-o", str(output_path), "-"],
    ]

    try:
        for cmd in cmd_variants:
            output_path.write_text("", encoding="utf-8")
            result = subprocess.run(
                cmd,
                input=prompt,           # 프롬프트를 stdin으로 전달
                capture_output=True, text=True,
                encoding="utf-8", timeout=120,
                env=clean_env,
                creationflags=_CREATE_NO_WINDOW,
            )
            response = output_path.read_text(encoding="utf-8", errors="ignore").strip()
            if result.returncode == 0 and response:
                return response
            if cmd == cmd_variants[-1]:
                stderr = result.stderr.strip()
                if stderr:
                    _err(stderr[:200])
                elif result.returncode != 0:
                    _err(f"종료코드 {result.returncode} (stdout 비어있음)")
    except FileNotFoundError:
        _err("'codex.cmd' 명령어를 찾을 수 없음 — Codex CLI 설치 필요")
        return ""
    except subprocess.TimeoutExpired:
        _err("응답 시간 초과 (120초)")
        return ""
    except Exception as e:
        _err(str(e))
        return ""
    finally:
        try:
            output_path.unlink(missing_ok=True)
        except Exception:
            pass
    return ""


def _call_ai(prompt: str, _log=None) -> str:
    response = _call_claude(prompt, _log=_log)
    if response:
        return response
    return _call_codex(prompt, _log=_log)


def generate_topics_by_ai(
    category: str,
    trends: list[str],
    platform: str = "티스토리",
    count: int = 10,
    existing_topics: list[str] = None,
    level: str = "중급",
    _log=None,
) -> list[str]:
    """
    카테고리 + 플랫폼 + 난이도별 특화 규칙으로 블로그 주제 생성.
    반환: 주제 문자열 목록
    """
    trend_str = ", ".join(trends[:10]) if trends else "없음"
    platform_rule = PLATFORM_TOPIC_RULES.get(platform, "")
    level_rule = LEVEL_TOPIC_RULES.get(level, "")

    # 기존 주제를 검색 의도 기준으로 분류해서 프롬프트에 포함
    existing_block = ""
    if existing_topics:
        existing_list = "\n".join(f"- {t}" for t in existing_topics[:50])
        existing_block = f"""
이미 작성된 주제 목록 (아래 목록과 검색 의도가 겹치는 주제는 생성 금지):
{existing_list}

검색 의도 중복 판단 기준:
- 같은 기능/도구를 다루더라도 아래 중 하나라도 다르면 중복이 아님
  · 해결하려는 문제 (기본 사용 vs 오류 해결 vs 응용/자동화 vs 비교)
  · 대상 독자 수준 (초보자 vs 실무자)
  · 결과물 (단순 이해 vs 실무 적용 vs 자동화)
- 위 세 가지가 모두 같으면 중복으로 판단하고 생성하지 말 것
"""

    prompt = f"""블로그 주제를 {count}개 생성해주세요.

카테고리: {category}
타겟 플랫폼: {platform}
난이도: {level}
{level_rule}
현재 구글 트렌드 인기 키워드: {trend_str}
{existing_block}
{platform_rule}

공통 조건:
1. 카테고리 "{category}"에 정확히 맞을 것
2. 위 [{platform} 특화 주제 규칙]의 필수 제목 형식을 반드시 따를 것
3. 위 [난이도: {level}] 규칙의 "허용" 범위 안에서만 만들고, "금지" 항목에 해당하는 주제는 절대 만들지 말 것
4. 트렌드 키워드와 자연스럽게 연결되면 반영, 억지로 끼워 넣지 말 것
5. 제목만 봐도 클릭하고 싶어지는 스타일
6. 연도(2026)를 붙이면 검색량 UP → 적극 활용 (2024·2025 사용 금지)
7. 이미 작성된 주제와 검색 의도가 겹치지 않을 것

출력 형식 (번호와 주제만, 설명 없이):
1. 주제1
2. 주제2
...
{count}. 주제{count}"""

    response = _call_ai(prompt, _log=_log)
    if not response:
        return []

    topics = []
    for line in response.splitlines():
        line = line.strip()
        match = re.match(r"^\d+[.)]\s+(.+)$", line)
        if match:
            topics.append(match.group(1).strip())
    return topics


# ══════════════════════════════════════════════════════════
# 주제 풀 관리 (플랫폼별 분리)
# ══════════════════════════════════════════════════════════

def _empty_pool() -> dict:
    """초기 풀 구조: {카테고리: {플랫폼: {난이도: []}}}"""
    return {cat: {p: {lv: [] for lv in LEVELS} for p in PLATFORMS} for cat in CATEGORIES.values()}


def load_pool() -> dict:
    """주제 풀 로드 (구버전 자동 마이그레이션 포함)"""
    if not POOL_PATH.exists():
        return _empty_pool()

    with open(POOL_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    first_val = next(iter(data.values()), None)

    # 구버전(flat) 구조 감지: {cat: [list]} → {cat: {platform: {level: [list]}}}
    if isinstance(first_val, list):
        print("[topic_pool] 구버전(flat) 감지 → 플랫폼·난이도 구조로 자동 마이그레이션")
        migrated = _empty_pool()
        for cat, topics in data.items():
            if cat in migrated:
                migrated[cat]["네이버"]["중급"] = topics  # 기존 주제는 네이버/중급으로 이동
        save_pool(migrated)
        return migrated

    # 구버전(플랫폼별, 난이도 없음) 감지: {cat: {platform: [list]}} → {cat: {platform: {level: [list]}}}
    first_platform_val = next(iter(first_val.values()), None) if isinstance(first_val, dict) else None
    if isinstance(first_platform_val, list):
        print("[topic_pool] 구버전(난이도 없음) 감지 → 난이도 구조로 자동 마이그레이션")
        migrated = _empty_pool()
        for cat, platforms in data.items():
            if cat not in migrated:
                continue
            for platform, topics in platforms.items():
                if platform in migrated[cat]:
                    migrated[cat][platform]["중급"] = topics  # 기존 주제는 중급으로 이동
        save_pool(migrated)
        return migrated

    return data


def save_pool(pool: dict):
    """주제 풀 저장"""
    with open(POOL_PATH, "w", encoding="utf-8") as f:
        json.dump(pool, f, ensure_ascii=False, indent=2)


def add_topics_to_pool(category: str, platform: str, level: str, topics: list[str]) -> int:
    """
    주제 풀에 새 주제 추가 (중복 제거 포함).
    반환: 실제로 추가된 수
    """
    pool = load_pool()
    if category not in pool:
        pool[category] = {p: {lv: [] for lv in LEVELS} for p in PLATFORMS}
    if platform not in pool[category]:
        pool[category][platform] = {lv: [] for lv in LEVELS}
    if level not in pool[category][platform]:
        pool[category][platform][level] = []

    existing = set(pool[category][platform][level])
    added = 0
    for topic in topics:
        if topic in existing:
            continue
        if is_duplicate(topic):
            continue
        existing.add(topic)
        added += 1

    pool[category][platform][level] = list(existing)
    save_pool(pool)
    return added


def replace_topics_in_pool(category: str, platform: str, level: str, topics: list[str]) -> int:
    """
    해당 카테고리·플랫폼·난이도 버킷을 새 주제로 통째로 교체 (이전 목록 삭제).
    반환: 실제로 남은 수 (중복 제거 후)
    """
    pool = load_pool()
    if category not in pool:
        pool[category] = {p: {lv: [] for lv in LEVELS} for p in PLATFORMS}
    if platform not in pool[category]:
        pool[category][platform] = {lv: [] for lv in LEVELS}

    kept = []
    seen = set()
    for topic in topics:
        if topic in seen or is_duplicate(topic):
            continue
        seen.add(topic)
        kept.append(topic)

    pool[category][platform][level] = kept
    save_pool(pool)
    return len(kept)


def get_next_topic(category: str, platform: str = "티스토리", level: str = "중급") -> str | None:
    """
    플랫폼·난이도별 주제 풀에서 다음 주제 하나를 꺼냄 (FIFO).
    꺼낸 주제는 풀에서 제거됨.
    """
    pool = load_pool()
    topics = pool.get(category, {}).get(platform, {}).get(level, [])
    if not topics:
        return None
    topic = topics.pop(0)
    pool[category][platform][level] = topics
    save_pool(pool)
    return topic


def get_pool_status() -> dict:
    """카테고리 × 플랫폼 × 난이도별 남은 주제 수 반환"""
    pool = load_pool()
    status = {}
    for cat, platforms in pool.items():
        status[cat] = {}
        for p, levels in platforms.items():
            if isinstance(levels, dict):
                status[cat][p] = {lv: len(topics) for lv, topics in levels.items()}
            else:
                status[cat][p] = {"중급": len(levels)}
    return status


def remove_topic(category: str, platform: str, level: str, topic: str):
    """특정 주제를 플랫폼·난이도별 풀에서 제거"""
    pool = load_pool()
    if category in pool and platform in pool[category] and level in pool[category][platform]:
        if topic in pool[category][platform][level]:
            pool[category][platform][level].remove(topic)
            save_pool(pool)


# ══════════════════════════════════════════════════════════
# 통합 실행 함수
# ══════════════════════════════════════════════════════════

def refresh_topic_pool(
    categories: list[str] = None,
    platforms: list[str] = None,
    levels: list[str] = None,
    topics_per_category: int = 10,
    progress_callback=None,
) -> dict:
    """
    선택한 카테고리 × 플랫폼 × 난이도 조합의 주제 풀을 새로고침.

    Args:
        categories: 갱신할 카테고리 목록 (None이면 전체)
        platforms: 갱신할 플랫폼 목록 (None이면 전체)
        levels: 갱신할 난이도 목록 (None이면 전체)
        topics_per_category: 조합당 생성할 주제 수
        progress_callback: (message, tag) 콜백 함수

    Returns:
        {category: {platform: {level: added_count}}} 딕셔너리
    """
    def log(msg, tag=""):
        if progress_callback:
            progress_callback(msg, tag)

    target_cats = categories or list(CATEGORIES.values())
    target_platforms = platforms or PLATFORMS
    target_levels = levels or LEVELS
    result = {}

    # 1. Google Trends 수집
    log("🌐  Google Trends 수집 중...", "dim")
    trends = fetch_google_trends()
    if trends:
        log(f"  ✅ 트렌드 키워드 {len(trends)}개 수집 완료\n", "ok")
    else:
        log("  ⚠️  트렌드 수집 실패 — 트렌드 없이 주제 생성 진행\n", "warn")

    # 2. 카테고리 × 플랫폼 × 난이도 조합으로 주제 생성
    from duplicate_checker import get_all_titles
    for category in target_cats:
        result[category] = {}
        for platform in target_platforms:
            result[category][platform] = {}
            for level in target_levels:
                log(f"\n📝  [{category}] × [{platform}] × [{level}] 주제 생성 중...", "dim")
                # 다른 난이도 버킷의 주제는 중복 판단에서 제외 (같은 난이도 재생성 시 이전 목록은 교체됨)
                topics = generate_topics_by_ai(
                    category, trends, platform, topics_per_category,
                    existing_topics=get_all_titles(), level=level, _log=progress_callback
                )
                if not topics:
                    log("  Claude 응답 없음\n", "warn")
                    result[category][platform][level] = 0
                    continue

                kept = replace_topics_in_pool(category, platform, level, topics)
                log(f"  {kept}개로 교체 (생성 {len(topics)}개 중 중복 제외, 이전 목록은 삭제됨)\n", "ok")
                result[category][platform][level] = kept

    log("\n✅  주제 풀 갱신 완료\n", "ok")
    return result
