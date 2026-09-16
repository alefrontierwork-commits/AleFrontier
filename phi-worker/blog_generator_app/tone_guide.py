# ============================================================
# 블로그 어투 가이드 & 프롬프트 템플릿
# 목적: 초보부터 초고급까지 난이도에 맞는 블로그 글 생성
# ============================================================

# ── 독자 페르소나 ──────────────────────────────────────────
READER_PERSONA = """
이 글의 독자는 다음과 같습니다:
- 해당 툴이나 주제를 한 번도 써본 적 없는 완전 초보자
- 전문 용어를 모르는 일반인 (초등학생도 이해할 수 있는 수준)
- 글만 보고 혼자 따라할 수 있어야 함
- 클릭 위치, 버튼 이름까지 모두 설명 필요
"""

# ── 언어 옵션 ─────────────────────────────────────────────
LANGUAGES = ["한글+English 병렬", "한국어", "English"]

STRUCTURE_RULE = """
[FIXED ARTICLE STRUCTURE — MUST FOLLOW EXACTLY]
1. 서론 / Introduction
2. 본론1: 개념 설명 / Main Part 1: Concept explanation
3. 본론2: 실제 연습 1개 / Main Part 2: exactly ONE practical exercise
4. FAQ: exactly 3 questions and answers
5. 결론 / Conclusion
Do not create three examples, multiple exercises, or extra major sections.
"""

from content_strategy import get_level_directive

READER_PERSONA_EN = """
The reader of this post is:
- A complete beginner who has never used this tool or topic before
- A general reader unfamiliar with technical jargon (explain at a level an elementary school kid could follow)
- Someone who must be able to follow along using the article alone
- Someone who needs every click location and button name spelled out
"""

ADVANCED_PERSONA = """
이 글의 독자는 기본 개념을 이미 알고 있으며, 실제 문제를 해결하거나 취업 포트폴리오를 만들고 있습니다.
- 기초 메뉴 설명보다 설계 판단, 재현 가능한 실험, 실패 원인과 검증에 관심이 있음
- 코드나 도구 사용법뿐 아니라 왜 이 방법을 택했는지 설명할 수 있어야 함
- 결과를 수치로 평가하고 한계와 다음 개선안을 제시해야 함
"""

ADVANCED_PERSONA_EN = """
The reader already knows the fundamentals and is solving a real problem or building a job portfolio.
- Prioritize design decisions, reproducible experiments, failure analysis, and validation over basic UI guidance
- Explain why each approach was chosen, not only how to execute it
- Evaluate results quantitatively and state limitations and next improvements
"""

TONE_RULES_EN = """
[Up-to-date information]
- Reflect the latest version/UI/features as of 2026
- Do not mention deprecated methods from older versions
- Where versions or dates matter, state "as of 2026"
- For software pricing, note "based on the latest official website"
- Use "as of 2026" consistently for year references (never mix in 2024/2025)
- Mentioning "as of 2026" once in the intro is enough; no need to repeat it

[Voice & tone]
- Friendly, conversational English (contractions like "you'll", "it's" are fine)
- Address the reader directly as "you"
- Avoid stiff, academic phrasing
- Ask the reader engaging questions (e.g., "Ever opened it up and thought, 'what is all this?'")

[Sentence structure]
- One idea per sentence
- Keep sentences short and clear
- Keep paragraphs to 3–4 sentences

[Banned expressions]
- "Today, we will learn about ..." → banned
- "In this article, we will look at ..." → banned
- "That concludes our overview of ..." → banned
- "Simply follow the steps below" → banned
- Bare numbered lists with no explanation → banned
"""


def get_language_directive(language: str) -> str:
    """영어 모드일 때 프롬프트에 삽입할 언어 지시문 (한국어면 빈 문자열)"""
    if language == "한글+English 병렬":
        return """
[BILINGUAL PARALLEL OUTPUT — CRITICAL]
- Write every section as a Korean block immediately followed by its English translation.
- Keep the same meaning, examples, steps, FAQ numbering, and headings in both languages.
- Korean text outside headings must be no more than 2,000 characters in total.
- Do not add a separate English-only appendix; use Korean → English pairs throughout.
"""
    if language != "English":
        return ""
    return """
[LANGUAGE — CRITICAL]
- Write the ENTIRE output in natural, fluent English. Do NOT write in Korean.
- The rules above may contain Korean example phrases — translate their intent into natural English equivalents.
- Use "as of 2026" for year references. Never write 2024 or 2025.
- Keep UI navigation notation: paths like "Top menu → [File] → [Options]" and numbered click steps ① ② ③.
"""

# ── 어투 & 톤 규칙 ────────────────────────────────────────
TONE_RULES = """
[최신 정보 기준]
- 2026년 현재 기준 최신 버전/UI/기능을 반영할 것
- 구버전 방식(deprecated)은 언급하지 말 것
- 버전이나 날짜가 중요한 내용은 "2026년 기준" 명시
- 소프트웨어 가격·요금제는 "최신 공식 홈페이지 기준" 표기
- 연도 표기는 글 전체에서 "2026년 기준"으로 통일 (2024·2025 혼재 금지)
- 서론에서 2026년 기준을 한 번 명시하면 이후 반복하지 않아도 됨

[말투]
- 편안한 존댓말 사용 (예: "~해요", "~거든요", "~거예요")
- 딱딱한 문어체 금지 (예: "~합니다", "~입니다" 위주 지양)
- 독자에게 말을 거는 방식 (예: "혹시 ~한 적 있으세요?", "여러분도 ~하셨나요?")

[문장 구조]
- 한 문장에 하나의 정보만
- 문장은 짧고 간결하게
- 단락은 3~4문장 이내

[금지 표현]
- "오늘은 ~에 대해 알아보겠습니다" → 금지
- "이상으로 ~를 알아보았습니다" → 금지
- "다음 단계를 따라 하시면 됩니다" → 금지
- 번호 나열만 하는 단순 목록 → 금지
"""

# ── 섹션별 작성 규칙 ──────────────────────────────────────
SECTION_RULES = """
[서론]
- 독자가 공감할 만한 상황이나 질문으로 시작
- 예: "혹시 처음 켰을 때 '이게 뭐지?' 싶었던 적 있으세요?"
- 왜 이 글이 도움이 되는지 한 줄로 설명
- 겁먹지 않도록 친근하게 안심시키기
- 카테고리와 툴의 관계 연결 필수: 카테고리 상위 제품/생태계의 일부라면 서론에서 한 문장으로 명시
  예: "Teams는 Microsoft 365(Office 365)에 포함된 협업 도구예요"
  예: "Confluence는 Atlassian 생태계의 문서 협업 툴이에요"
  → 이 연결 문장이 없으면 독자는 왜 이 카테고리에서 이 글이 나왔는지 혼란스러워요

[UI 탐색 설명 규칙 — 모든 섹션 공통 적용]
- 메뉴/버튼/탭 위치는 반드시 경로 형태로 명시
  예: "상단 메뉴 → [파일] → [옵션] → [수식] 탭"
  예: "화면 왼쪽 사이드바 → 톱니바퀴 아이콘(⚙) → [설정]"
- 처음 보는 사람도 따라할 수 있도록 클릭 순서를 번호로
  예: "① 화면 오른쪽 위 프로필 사진 클릭 → ② [계정 설정] 선택 → ③ [보안] 탭"
- 버튼/메뉴 이름은 [ ] 대괄호로 표기
- 위치 설명 시 "상단/하단/왼쪽/오른쪽/가운데" 방향 반드시 포함
- 아이콘만 있는 버튼은 모양 묘사 포함
  예: "[저장] 버튼(플로피 디스크 모양 💾)" 또는 "[더보기] 버튼(점 세 개 ···)"

[본문1 - 개념 설명]
- 핵심 개념은 3~5개 작성 (너무 적으면 내용이 빈약해 보임)
- 각 개념당 4~6문장으로 충분히 설명 (짧으면 이해하기 어려움)
- 전문 용어 등장 시 반드시 바로 뒤에 쉬운 설명 추가
  예: "콜라이더(Collider) — 쉽게 말하면 '보이지 않는 충돌 벽'이에요"
- 개념 설명 전에 "왜 이게 필요한지" 한 줄 먼저
- 비유나 실생활 예시 반드시 포함
- 기능 소개 시 해당 기능이 있는 메뉴 위치를 함께 안내
  예: "이 기능은 상단 메뉴 [삽입] → [피벗 테이블]에서 찾을 수 있어요"

[본문2 - 예제 문제]
- 실수하기 쉬운 상황 먼저 공감
  예: "여기서 빨간 오류가 뜨는 분들 분명히 계실 거예요. 저도 처음엔 여기서 막혔거든요."
- 오류 재현 → 원인 설명 → 해결 방법 순서
- 해결 단계는 반드시 아래 형식으로 작성:
  "① [메뉴명] 클릭 (화면 ○○ 위치) → ② [옵션명] 선택 → ③ [확인] 클릭"
- 스크린샷 없이도 따라할 수 있도록 UI 위치를 텍스트로 완전히 설명

[Q&A]
- 반드시 정확히 3개 작성 (2개 이하·4개 이상 모두 불합격)
- 질문은 반드시 이 글의 주제와 본문 내용을 기반으로 작성 (엉뚱한 일반 질문 금지)
  예: 주제가 "Teams 채널 만들기"라면 → "채널 삭제는 어떻게 하나요?", "채널 이름을 바꾸고 싶은데 어디서 하나요?" 처럼 주제 연관 질문
- 실제 독자가 글을 읽다가 생길 법한 궁금증 위주로 (검색창에 직접 칠 법한 질문)
- 답변은 반드시 5줄 이상으로 충분히 작성 (짧으면 불합격)
  - 단순 "네/아니오" 답변 금지 — 왜 그런지, 어떻게 하면 되는지 설명 포함
  - 관련 경로·버튼·설정 위치도 같이 안내
  - 예시나 비유로 이해를 도울 것
- 예시 질문 유형: 설정 변경 방법, 오류 상황 대처, 권한·계정 문제, 유료/무료 차이, 모바일 사용 여부

[결론]
- 오늘 배운 핵심 2~3가지 요약
- 독자를 격려하는 문장으로 마무리
- 댓글/질문 유도로 끝내기
  예: "막히는 부분 있으면 댓글로 남겨주시면 같이 해결해봐요!"
"""

# ── 플랫폼별 특화 규칙 ────────────────────────────────────
PLATFORMS = ["네이버", "티스토리", "블로그스팟", "워드프레스"]

PLATFORM_RULES = {
    "네이버": """
[네이버 블로그 특화 규칙]
목표: 네이버 검색 상위 노출 + 이웃/방문자 친화

글쓰기 스타일:
- 극도로 구어체 (예: "진짜요?", "대박이죠?", "저도 처음엔 몰랐어요 ㅎㅎ")
- 단락은 2~3문장 이내로 짧게 끊기 (모바일 가독성)
- 볼드(**굵게**)로 핵심 키워드 자주 강조
- 첫 문장은 질문이나 공감으로 시작 (예: "혹시 이런 적 있으세요?")
- 이모지는 사용하지 말 것

네이버 SEO 포인트:
- 제목에 검색 키워드를 자연스럽게 2~3개 포함
- 본문 앞부분에 핵심 키워드 3회 이상 등장
- 소제목(##)마다 키워드 포함

마무리 필수 요소:
- "도움이 됐다면 공감 눌러주세요"
- "궁금한 거 있으면 댓글로 남겨주세요!"
- 마지막에 관련 해시태그 5개 이상 (예: #Office365 #엑셀초보 #오피스365사용법)
""",

    "티스토리": """
[티스토리 특화 규칙]
목표: 구글 검색 상위 노출 (구글 SEO 최적화) + 애드센스 수익

글쓰기 스타일:
- 전문적이지만 친근한 톤 (너무 딱딱하지 않게)
- 단락은 4~5문장, 충분한 내용 밀도 유지
- H2(##), H3(###) 소제목을 계층적으로 활용
- 핵심 정보를 표(Table)나 목록으로 정리
- 코드나 설정값은 코드블록(```)으로 표시

구글 SEO 포인트:
- 첫 단락(150자 내)에 핵심 키워드 자연스럽게 포함 → 구글 메타 설명으로 활용
- 소제목에 "방법", "하는 법", "완전 정복", "총정리" 같은 검색어 패턴 포함
- 글 중간에 "이 글에서 배울 내용:" 요약 박스 포함
- 결론 전에 핵심 내용 bullet 요약

마무리 필수 요소:
- "이 글이 도움이 됐다면 북마크해두세요!"
- 관련 글 추천 문구 (예: "다음 글에서는 ~에 대해 다룰 예정이에요")
""",

    "블로그스팟": """
[블로그스팟(Blogger) 특화 규칙]
목표: 구글 애드센스 수익 극대화 + 글로벌/검색 트래픽 확보

글쓰기 스타일:
- 명확하고 구조적인 글 (구글 Featured Snippet 노림)
- 각 섹션 시작에 "이 섹션에서 다룰 내용을 한 줄로" 요약
- 스캐너블(Scannable)한 구조: 짧은 단락 + 소제목 + 리스트 조합
- 전문 용어 옆에 영문 병기 (예: 피벗 테이블(Pivot Table))

구글 AdSense/SEO 포인트:
- 제목과 H2에 상업적 키워드 포함 (예: "추천", "최고의", "2026년", "비교")
- FAQ 섹션을 구조화된 Q&A 형식으로 작성 (FAQ Schema 적합)
- 글 초반에 "결론 먼저" 제시 → 독자 이탈 방지, 체류시간 증가
- 영어 키워드 자연스럽게 병기 (해외 검색 트래픽 유입)

마무리 필수 요소:
- "Subscribe to stay updated!" 또는 "구독하고 최신 정보 받아보세요"
- 관련 영어 태그 3개 포함 (예: Tag: Office365, Microsoft, Productivity)
""",

    "워드프레스": """
[워드프레스 특화 규칙]
목표: 직접 소유한 도메인에 자산 축적 — 구글 SEO + 시리즈 회유 + 이메일 구독 확보

글쓰기 스타일:
- 전문적이면서 읽기 편한 톤 (실무자가 검색으로 들어온다고 가정)
- 단락은 4~5문장, 각 소제목이 독립적으로 읽혀도 이해되게 작성
- H2(##)를 목차 기준으로 사용 — 워드프레스 목차 플러그인이 H2를 자동 수집
- 핵심 정보는 표(Table), 명령어·코드는 코드블록(```)으로 표시
- 이미지가 필요한 자리에는 "[이미지: 설명]" 형태로 alt 텍스트 초안을 남길 것

구글 SEO 포인트:
- 첫 단락(150자 내)에 핵심 키워드 포함 → 메타 설명으로 재사용
- 소제목에 "방법", "하는 법", "차이", "오류 해결" 같은 검색 의도 표현 포함
- 같은 시리즈나 관련 주제로 이어지는 내부 링크 자리를 2~3개 표시할 것
  예: "→ 관련 글: [Day 2] SELECT / WHERE / ORDER BY / LIMIT 쿼리 20개"
- 글 마지막에 영문 슬러그 제안을 한 줄로 남길 것
  예: "slug: postgresql-install-sample-db-psql-check"

마무리 필수 요소:
- 다음 편 예고 한 줄 (시리즈 회유)
- 이메일 구독 유도 문구 (예: "새 글이 올라오면 메일로 받아보세요")
- 댓글 질문 유도
""",
}

# ── 카테고리 14종 ─────────────────────────────────────────
CATEGORIES = {
    1:  "Office 365",
    2:  "노션",
    3:  "피그마",
    4:  "블렌더",
    5:  "유니티",
    6:  "언리얼",
    7:  "컨플루언스",
    8:  "지라",
    9:  "파이썬",
    10: "트렐로",
    11: "일반 IT",
    12: "캔바",
    13: "데이터 사이언스",
    14: "AI",
}

# ── 목차 생성 프롬프트 ────────────────────────────────────
def get_outline_prompt(category: str, topic: str, platform: str = "티스토리",
                       language: str = "한국어", level: str = "중급") -> str:
    _hints = {
        "네이버": "네이버 블로그 독자를 위한 친근하고 공감가는 목차",
        "티스토리": "구글 SEO에 최적화된 체계적인 목차",
        "블로그스팟": "구글 AdSense 친화적이고 스캐너블한 목차",
        "워드프레스": "시리즈 회유와 내부 링크를 고려한 체계적인 목차",
    }
    platform_hint = _hints.get(platform, "")

    return f"""당신은 블로그 글의 목차를 만드는 전문가입니다.

카테고리: {category}
주제: {topic}
타겟 플랫폼: {platform} ({platform_hint})
작성 언어: {language}
{get_language_directive(language)}
{STRUCTURE_RULE}
{get_level_directive(level, topic)}
아래 조건에 맞는 목차를 생성해주세요:
1. 주제와 완전히 일치하는 내용으로만 구성
2. 선택한 난이도({level})의 독자 수준과 결과물에 맞게 구성
3. 서론 / 본문1 / 본문2(실습 1개) / Q&A / 결론 구조 유지
4. 각 섹션에 다룰 내용을 1~2줄로 설명
5. {platform} 플랫폼 특성에 맞게 소제목 스타일 조정
6. 목차의 모든 내용은 반드시 "{language}"로 작성

출력 형식:
- 서론: [내용 설명]
- 본문1: [내용 설명]
- 본문2 실습: [내용 설명]
- Q&A: [예상 질문 정확히 3개]
- 결론: [내용 설명]
"""

# ── 목차 검토 프롬프트 ────────────────────────────────────
def get_outline_review_prompt(category: str, topic: str, outline: str, platform: str = "티스토리",
                              language: str = "한국어", level: str = "중급") -> str:
    return f"""아래 목차가 주제와 완전히 일치하는지 검토해주세요.

카테고리: {category}
주제: {topic}
타겟 플랫폼: {platform}
작성 언어: {language}
난이도: {level}
{get_level_directive(level, topic)}

목차:
{outline}

검토 기준:
1. 모든 섹션이 주제인 "{topic}"에 집중하고 있는가?
2. 주제와 관련 없는 내용이 포함되어 있는가?
3. 선택한 난이도({level})에 비해 너무 쉽거나 설명 없이 지나치게 어려운 내용이 있는가?
4. {platform} 플랫폼에 어울리는 구성인가?
5. 목차가 "{language}" 언어로 작성되어 있는가? (다른 언어로 되어 있으면 "수정 필요")

출력 형식 (목차가 영어여도 판정은 반드시 아래 한국어 형식 그대로):
- 판정: [적합 / 수정 필요]
- 문제점: [있으면 구체적으로]
- 수정 제안: [있으면 구체적으로]
"""

# ── 본문 생성 프롬프트 ────────────────────────────────────
def get_content_prompt(category: str, topic: str, outline: str, platform: str = "티스토리",
                       language: str = "한국어", level: str = "중급") -> str:
    platform_rules = PLATFORM_RULES.get(platform, "")
    is_en = language == "English"
    persona = ((READER_PERSONA_EN if is_en else READER_PERSONA) if level == "초보"
               else (ADVANCED_PERSONA_EN if is_en else ADVANCED_PERSONA))
    tone = TONE_RULES_EN if is_en else TONE_RULES
    bilingual = language == "한글+English 병렬"
    length_rule = (
        "- Korean text must be 2,000 characters or fewer; every Korean block must have an adjacent English translation"
        if bilingual else
        "- English translation has no separate length limit; preserve the fixed structure and meaning"
        if is_en else
        "- Q&A를 제외한 전체 글자 수 1,500자 이상 (공백 포함 기준 — 반드시 충족)"
    )
    year_rule = (
        '- 연도 표기는 "as of 2026"으로 통일 (2024·2025 표기 절대 금지)'
        if is_en else
        '- 연도 표기는 "2026년 기준"으로 통일 (2024·2025 표기 절대 금지)'
    )
    return f"""당신은 블로그 글을 쓰는 전문 작가입니다.

카테고리: {category}
주제: {topic}
타겟 플랫폼: {platform}
작성 언어: {language}
{get_language_directive(language)}
{get_level_directive(level, topic)}
확정된 목차:
{outline}

아래 독자 정보와 작성 규칙을 반드시 지켜서 글을 작성해주세요.

{persona}

{tone}

{SECTION_RULES}

{STRUCTURE_RULE}

{platform_rules}

추가 규칙:
{length_rule}
- Q&A는 반드시 정확히 3개 작성 (2개 이하·4개 이상 불합격)
- Q&A 질문은 이 글의 주제·내용과 직접 연관된 것만 (엉뚱한 일반 질문 금지)
- Q&A 답변은 반드시 5줄 이상 — 이유·방법·경로·예시 포함, 단순 한두 줄 답변은 불합격
- 본문1은 개념 3~5개를 각각 4~6문장으로 충분히 설명할 것
- 본문2의 실습 1개는 STEP을 5개 이상 포함하고, 실제로 따라할 수 있는 구체적인 내용
- 오류 재현 상황은 반드시 포함
- 사람이 직접 쓴 것처럼 자연스럽게 작성
- 절대 "오늘은 ~에 대해 알아보겠습니다"로 시작 금지
- 서론에 "{category}" 카테고리와 주제 툴의 관계를 한 문장으로 연결 필수
- 위의 [{platform} 특화 규칙]을 반드시 적용할 것 (단, 글 언어는 "{language}" 유지)
{year_rule}
- 메뉴/버튼 위치는 "상단 메뉴 → [파일] → [옵션]" 형식으로 경로 명시 필수
- 모든 클릭 단계는 ①②③ 번호로 순서 표기
- 스크린샷 없이도 100% 따라할 수 있는 수준으로 작성

지금 바로 글을 작성해주세요.
"""

# ── 메타 디스크립션 + 해시태그 생성 프롬프트 ─────────────
def get_meta_prompt(category: str, topic: str, content: str, platform: str = "티스토리",
                    language: str = "한국어") -> str:
    is_en = language == "English"
    bilingual = language == "한글+English 병렬"
    platform_hashtag_hints = {
        "네이버": "한국어 해시태그, 구어체·감성적인 표현 포함 (예: #엑셀초보 #직장인엑셀 #엑셀팁)",
        "티스토리": "검색 의도 반영 해시태그, 한국어+영어 혼용 가능 (예: #엑셀VLOOKUP #Excel함수 #엑셀실무)",
        "블로그스팟": "영어 해시태그 위주, SEO 상업적 키워드 포함 (예: #Excel #VLOOKUP #MicrosoftOffice)",
        "워드프레스": "검색 의도 중심 태그, 한국어+영어 혼용 (예: #PostgreSQL #SQL기초 #데이터분석)",
    }
    hashtag_hint = platform_hashtag_hints.get(platform, "")
    if language == "English":
        hashtag_hint = "영어 해시태그만 사용, SEO 검색 키워드 포함 (예: #Excel #VLOOKUP #MicrosoftOffice)"

    lang_note = (
        "\n[언어] 메타 디스크립션과 해시태그를 모두 자연스러운 영어(English)로 작성하세요.\n"
        if language == "English" else ""
    )

    return f"""아래 블로그 글을 분석해서 SEO 메타 디스크립션과 해시태그를 생성해주세요.

카테고리: {category}
주제: {topic}
타겟 플랫폼: {platform}
작성 언어: {language}
{lang_note}
글 내용 (앞부분):
{content[:1500]}

[메타 디스크립션 규칙]
- 정확히 150자 이내 (공백 포함)
- 검색 결과에서 클릭을 유도하는 문장
- 핵심 키워드를 자연스럽게 포함
- 독자가 얻는 이점을 명확히 제시
- 광고성 문구 금지 ("최고의", "완벽한" 등 과장 표현 지양)

[해시태그 규칙]
- 정확히 10개
- {hashtag_hint}
- 검색량이 많은 순서로 정렬
- 각 태그 앞에 # 붙이기
- 한 줄에 모두 나열 (공백으로 구분)

출력 형식 (이 형식 그대로, 다른 설명 없이):
META: [메타 문장 150자 이내]
TAGS: #태그1 #태그2 #태그3 #태그4 #태그5 #태그6 #태그7 #태그8 #태그9 #태그10
"""

# ── 품질 체크 프롬프트 ────────────────────────────────────
def get_quality_check_prompt(category: str, topic: str, content: str, platform: str = "티스토리",
                             language: str = "한국어", level: str = "중급") -> str:
    lang_note = (
        "\n※ 이 글은 영어(English)로 작성된 글입니다. 영어 원어민 독자 기준으로 자연스러움을 평가하고, "
        "글에 한국어가 섞여 있으면 naturalness 점수를 크게 감점하세요.\n"
        if language == "English" else ""
    )
    return f"""아래 블로그 글의 품질을 검토해주세요.

카테고리: {category}
주제: {topic}
타겟 플랫폼: {platform}
작성 언어: {language}
난이도: {level}
{get_level_directive(level, topic)}
{lang_note}
글 내용:
{content}

검토 항목 (각 0~10점):
1. topic_fit    — 주제 일치도: 글 전체가 "{topic}"에 집중되어 있는가?
2. beginner     — 난이도 적합도: 글의 깊이와 설명이 선택 난이도({level})에 적합한가? 중급 이상이라면 초보 설명에 머물지 않는가?
3. naturalness  — 자연스러움: 사람이 쓴 것처럼 자연스러운가? ({language} 기준)
4. examples     — 응용 완성도: 실제 수요가 있는 문제 1개에 입력/출력, 검증 기준, 실패 시 수정법, 재사용 산출물이 있는가?
5. platform_fit — 플랫폼 적합도: {platform} 플랫폼 특화 규칙이 잘 반영됐는가?

반드시 아래 JSON 형식으로만 답하세요. 코드블록(```)이나 다른 설명 없이 순수 JSON만 출력합니다.
{{
  "scores": {{
    "topic_fit": <0-10>,
    "beginner": <0-10>,
    "naturalness": <0-10>,
    "examples": <0-10>,
    "platform_fit": <0-10>
  }},
  "total": <5개 합계, 0-50>,
  "comments": {{
    "topic_fit": "<한 줄 평가>",
    "beginner": "<한 줄 평가>",
    "naturalness": "<한 줄 평가>",
    "examples": "<한 줄 평가>",
    "platform_fit": "<한 줄 평가>"
  }},
  "weak_sections": ["<재작성이 필요한 섹션명, 없으면 빈 배열>"],
  "verdict": "<통과 또는 재작성 필요>"
}}
"""

# ── 재검수(수정) 프롬프트 ────────────────────────────────
def get_revise_prompt(category: str, topic: str, content: str, outline: str,
                      weak_sections=None, rule_issues=None,
                      platform: str = "티스토리", language: str = "한국어",
                      level: str = "중급") -> str:
    """지적된 약점만 타깃 수정. 전체 구조·강한 부분은 그대로 유지."""
    weak_sections = weak_sections or []
    rule_issues = rule_issues or []
    platform_rules = PLATFORM_RULES.get(platform, "")
    is_en = language == "English"
    persona = ((READER_PERSONA_EN if is_en else READER_PERSONA) if level == "초보"
               else (ADVANCED_PERSONA_EN if is_en else ADVANCED_PERSONA))
    tone = TONE_RULES_EN if is_en else TONE_RULES
    bilingual = language == "한글+English 병렬"
    length_rule = ("- Korean text 2,000자 이하 + 각 블록 직후 English translation"
                   if bilingual else
                   "- English translation has no separate length limit; preserve the fixed structure and meaning"
                   if is_en else "- Q&A 제외 본문 1,500자 이상")
    year_rule = ('- 연도 표기는 "as of 2026"으로 통일 (2024·2025 금지)'
                 if is_en else '- 연도 표기는 "2026년 기준"으로 통일 (2024·2025 금지)')

    weak_txt = "\n".join(f"- {w}" for w in weak_sections) or "- (LLM 지적 없음)"
    rule_txt = "\n".join(f"- {r}" for r in rule_issues) or "- (규칙 위반 없음)"

    return f"""아래 블로그 글에서 '지적된 부분만' 수정해주세요.
잘 쓰인 부분과 전체 구조(서론/본문1/본문2/Q&A/결론)는 그대로 유지하고,
문제로 지적된 섹션만 고쳐서 글 전체를 다시 출력합니다.

카테고리: {category}
주제: {topic}
타겟 플랫폼: {platform}
작성 언어: {language}
{get_language_directive(language)}
{get_level_directive(level, topic)}
[LLM 품질 검사가 지적한 약한 섹션]
{weak_txt}

[규칙 검사가 지적한 문제]
{rule_txt}

[수정 시 반드시 지킬 것]
- 글 전체를 "{language}" 언어로 유지
- Q&A는 정확히 3개 (주제와 직접 연관, 답변 5줄 이상)
{length_rule}
{year_rule}
- 메뉴/버튼 위치는 "[메뉴] → [옵션]" 경로 형식, 클릭 단계는 ①②③ 번호
- 금지 서두("오늘은 ~에 대해 알아보겠습니다" / "Today, we will learn about ...") 사용 금지

{persona}
{tone}
{platform_rules}

원본 목차:
{outline}

원본 글:
{content}

수정된 글 전체를 지금 바로 출력해주세요. (설명·머리말 없이 글 본문만)
"""
