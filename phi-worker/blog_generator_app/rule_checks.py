# ============================================================
# 규칙 기반 검사 모듈 (LLM 없이 동작)
# 목적: LLM 품질 검사 전에 결정적(deterministic) 규칙을 먼저 확인
#       → 값싸게 문제를 잡고, LLM이 틀렸을 때 비교 기준이 됨
# 사용: report = run_rule_checks(content); report["passed"], report["issues"]
# ============================================================

import re

# blog_generator 와 동일 기준 (순환 import 방지를 위해 상수만 로컬 정의)
MIN_CHARS = 5000        # 한국어: Q&A 제외 글자 수
MIN_WORDS_EN = 1500     # 영어: Q&A 제외 단어 수
QA_REQUIRED = 5

# 금지 표현 (tone_guide.TONE_RULES 기준) — 언어별
_BANNED_PATTERNS_KO = [
    (r"오늘은\s*.{0,20}에?\s*대해\s*알아보겠", '"오늘은 ~에 대해 알아보겠습니다" 형식 서두'),
    (r"이상으로\s*.{0,20}알아보았", '"이상으로 ~를 알아보았습니다" 형식 마무리'),
    (r"다음\s*단계를\s*따라\s*하시면\s*됩니다", '"다음 단계를 따라 하시면 됩니다" 표현'),
]
_BANNED_PATTERNS_EN = [
    (r"(?i)today,?\s+we\s+(?:will|are\s+going\s+to)\s+learn", '"Today, we will learn about ..." 형식 서두'),
    (r"(?i)in\s+this\s+(?:article|post),?\s+we\s+will", '"In this article, we will ..." 형식 서두'),
    (r"(?i)that\s+concludes\s+our", '"That concludes our ..." 형식 마무리'),
    (r"(?i)simply\s+follow\s+the\s+steps\s+below", '"Simply follow the steps below" 표현'),
]
# 하위 호환용 별칭 (기존 코드가 _BANNED_PATTERNS 를 참조할 수 있음)
_BANNED_PATTERNS = _BANNED_PATTERNS_KO

# Q&A 섹션 경계 (한국어·영어 제목 모두 지원)
_QA_SPLIT = re.compile(
    r"(Q&A|Q&amp;A|질문과 답변|자주 묻는 질문|FAQ|Frequently Asked Questions)",
    re.IGNORECASE,
)
# 개별 질문 마커: "Q1.", "### Q1.", "**Q.**", "질문 1" 등
# (소제목 #, 볼드 * 접두사를 허용해야 실제 글 형식을 놓치지 않음)
_QA_MARKER = re.compile(
    r"(?:^|\n)\s*(?:#{1,4}\s*)?(?:\*+\s*)?(?:Q\s*\d*\s*[\.\):]|질문\s*\d)",
    re.IGNORECASE,
)


def _split_body_and_qa(content: str):
    """본문과 Q&A 섹션을 분리 (없으면 qa는 빈 문자열)"""
    parts = _QA_SPLIT.split(content, maxsplit=1)
    if len(parts) >= 3:
        return parts[0], parts[2]
    return content, ""


def count_chars_without_qa(content: str) -> int:
    """Q&A 제외 글자 수 (줄바꿈만 제거, 공백 포함) — blog_generator 와 동일 기준"""
    body, _ = _split_body_and_qa(content)
    return len(body.replace("\n", ""))


def count_words_without_qa(content: str) -> int:
    """Q&A 제외 영어 단어 수 — 영어 글 분량 기준"""
    body, _ = _split_body_and_qa(content)
    return len(re.findall(r"[A-Za-z0-9']+", body))


def count_qa_items(content: str) -> int:
    """Q&A 섹션의 질문 개수"""
    _, qa = _split_body_and_qa(content)
    if not qa:
        return 0
    return len(_QA_MARKER.findall(qa))


def _check(name: str, passed: bool, detail: str, critical: bool = False) -> dict:
    return {"name": name, "passed": passed, "critical": critical, "detail": detail}


def run_rule_checks(content: str, min_chars: int = MIN_CHARS,
                    language: str = "한국어") -> dict:
    """
    결정적 규칙 검사 실행. (language="English"면 영어 기준으로 검사)
    반환:
      {
        "passed": bool,              # critical 항목이 모두 통과했는가
        "score": int,               # 통과 항목 수 / 전체 * 100
        "checks": [ {name, passed, critical, detail}, ... ],
        "issues": [ "...", ... ],   # 실패한 항목의 detail 목록
      }
    """
    is_en = language == "English"
    checks = []

    # 1) 분량 (critical) — 한국어: 글자 수 / 영어: 단어 수
    if is_en:
        words = count_words_without_qa(content)
        checks.append(_check(
            "분량(단어)", words >= MIN_WORDS_EN,
            f"{words:,}단어 (기준 {MIN_WORDS_EN:,}단어)", critical=True,
        ))
    else:
        chars = count_chars_without_qa(content)
        checks.append(_check(
            "글자 수", chars >= min_chars,
            f"{chars:,}자 (기준 {min_chars:,}자)", critical=True,
        ))

    # 2) Q&A 개수 정확히 5개 (critical)
    qa = count_qa_items(content)
    checks.append(_check(
        "Q&A 개수", qa == QA_REQUIRED,
        f"{qa}개 (기준 {QA_REQUIRED}개)", critical=True,
    ))

    # 3) 금지 표현 없음 (언어별 패턴)
    banned_patterns = _BANNED_PATTERNS_EN if is_en else _BANNED_PATTERNS_KO
    found_banned = [desc for pat, desc in banned_patterns if re.search(pat, content)]
    checks.append(_check(
        "금지 표현", not found_banned,
        "없음" if not found_banned else "발견: " + ", ".join(found_banned),
    ))

    # 4) 연도 일관성 (2026 기준, 2024/2025 표기 금지)
    if is_en:
        old_years = sorted(set(re.findall(r"\b20(?:24|25)\b", content)))
        has_2026 = bool(re.search(r"\b2026\b", content))
    else:
        old_years = sorted(set(re.findall(r"20(?:24|25)\s*년", content)))
        has_2026 = bool(re.search(r"2026\s*년", content))
    year_ok = has_2026 and not old_years
    if not has_2026:
        year_detail = "'2026년' 기준 표기 없음" if not is_en else "'2026' 기준 표기 없음"
    elif old_years:
        year_detail = "구버전 연도 표기 발견: " + ", ".join(old_years)
    else:
        year_detail = "2026년 기준 통일" if not is_en else "2026 기준 통일"
    checks.append(_check("연도 일관성", year_ok, year_detail))

    # 5) 소제목 구조 (## 최소 3개)
    headings = len(re.findall(r"(?:^|\n)#{2,3}\s+\S", content))
    checks.append(_check(
        "소제목 구조", headings >= 3,
        f"H2/H3 소제목 {headings}개",
    ))

    # 6) UI 경로 표기 (메뉴 경로 → 와 [ ] 대괄호)
    has_path = bool(re.search(r"\[[^\]]+\]\s*→|→\s*\[[^\]]+\]", content))
    checks.append(_check(
        "UI 경로 표기", has_path,
        "경로형 표기 있음" if has_path else "'[메뉴] → [옵션]' 형식 경로 없음",
    ))

    # 7) 번호 클릭 단계 (①②③ 또는 STEP)
    has_steps = bool(re.search(r"[①②③④⑤⑥⑦⑧⑨]|STEP\s*\d", content, re.IGNORECASE))
    checks.append(_check(
        "번호 단계", has_steps,
        "번호 클릭 단계 있음" if has_steps else "①②③ / STEP 형식 단계 없음",
    ))

    passed = all(c["passed"] for c in checks if c["critical"])
    n_pass = sum(1 for c in checks if c["passed"])
    score = round(n_pass / len(checks) * 100)
    issues = [f'{c["name"]}: {c["detail"]}' for c in checks if not c["passed"]]

    return {"passed": passed, "score": score, "checks": checks, "issues": issues}


def format_report(report: dict) -> str:
    """사람이 읽기 좋은 텍스트 리포트"""
    lines = [f"규칙 검사: {report['score']}점 / 100  ({'통과' if report['passed'] else '미달'})"]
    for c in report["checks"]:
        mark = "✅" if c["passed"] else ("❌" if c["critical"] else "⚠️")
        lines.append(f"  {mark} {c['name']}: {c['detail']}")
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        text = open(sys.argv[1], encoding="utf-8").read()
        print(format_report(run_rule_checks(text)))
    else:
        print("사용법: python rule_checks.py <글파일.md>")
