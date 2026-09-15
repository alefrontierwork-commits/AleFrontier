"""Deterministic pre-publish checks for Naver, Tistory, Blogger, and WordPress.

These checks are heuristics, not ranking guarantees. They deliberately avoid
claiming that a post will rank or be approved for ads.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import re
from typing import Callable


SUPPORTED_PLATFORMS = ("네이버", "티스토리", "블로그스팟", "워드프레스")


@dataclass(frozen=True)
class Issue:
    rule: str
    severity: str  # error, warning, info
    message: str
    location: str = "document"


def _issue(rule: str, severity: str, message: str, location: str = "document") -> Issue:
    return Issue(rule, severity, message, location)


def _title(content: str) -> str:
    first = next((line.strip() for line in content.splitlines() if line.strip()), "")
    return re.sub(r"^#+\s*", "", first).strip()


def _common(content: str, meta: str = "", tags: str = "", language: str = "한국어") -> list[Issue]:
    issues: list[Issue] = []
    title = _title(content)
    if not title:
        issues.append(_issue("COMMON_TITLE", "error", "제목이 없습니다.", "title"))
    if len(title) > 80:
        issues.append(_issue("COMMON_TITLE_LENGTH", "warning", "제목이 80자를 초과합니다.", "title"))
    if len(content) < 1200:
        issues.append(_issue("COMMON_MIN_LENGTH", "error", "본문이 너무 짧습니다.", "body"))
    if content.count("## ") < 2:
        issues.append(_issue("COMMON_HEADINGS", "warning", "H2 소제목이 2개 미만입니다.", "body"))
    if content.count("### Q") != 3:
        issues.append(_issue("COMMON_QA_COUNT", "error", "Q&A는 정확히 3개여야 합니다.", "qa"))
    if content.count("```") % 2:
        issues.append(_issue("COMMON_CODE_FENCE", "error", "닫히지 않은 코드블록이 있습니다.", "body"))
    if re.search(r"\b20(?:2[4-5])\b|2024년|2025년", content):
        issues.append(_issue("COMMON_STALE_YEAR", "warning", "오래된 연도 표현을 확인하세요.", "body"))
    if meta and len(meta) > 160:
        issues.append(_issue("META_LENGTH", "warning", "메타 설명이 160자를 초과합니다.", "meta"))
    if tags and len(tags.split()) != 10:
        issues.append(_issue("TAGS_COUNT", "error", "태그는 정확히 10개여야 합니다.", "tags"))
    if language == "한글+English 병렬":
        korean = len(re.findall(r"[가-힣]", content))
        english = len(re.findall(r"[A-Za-z]", content))
        if korean > 2000:
            issues.append(_issue("BILINGUAL_KOREAN_LIMIT", "error", "한글 본문이 2,000자를 초과합니다.", "body"))
        if english < 100:
            issues.append(_issue("BILINGUAL_ENGLISH_MISSING", "error", "영어 병렬 본문이 부족합니다.", "body"))
        required = ("서론", "본문1", "본문2", "FAQ", "결론")
        missing = [heading for heading in required if heading not in content]
        if missing:
            issues.append(_issue("BILINGUAL_STRUCTURE", "error", f"필수 구성 누락: {', '.join(missing)}", "structure"))
    if language in ("한글+English 병렬", "English"):
        exercises = re.findall(r"(?im)^#{2,4}\s*(?:실제\s*)?(?:연습|practice|practical exercise|example)\b", content)
        if len(exercises) != 1:
            issues.append(_issue("PRACTICE_COUNT", "error", "실제 연습은 정확히 1개여야 합니다.", "practice"))
    return issues


def _naver(content: str, meta: str, tags: str, language: str = "한국어") -> list[Issue]:
    issues = _common(content, meta, tags, language)
    title = _title(content)
    body = re.sub(r"^#.*$", "", content, flags=re.M)[:500]
    if not (20 <= len(title) <= 55):
        issues.append(_issue("NAVER_TITLE_LENGTH", "warning", "제목은 20~55자 범위를 권장합니다.", "title"))
    words = re.findall(r"[가-힣A-Za-z0-9]{2,}", title)
    if words and not any(word in body for word in words):
        issues.append(_issue("NAVER_EARLY_KEYWORD", "warning", "제목 핵심어가 본문 앞부분에 없습니다.", "body"))
    if len(re.findall(r"\n\s*\n", content)) < 3:
        issues.append(_issue("NAVER_MOBILE_PARAGRAPHS", "warning", "모바일용 짧은 단락 구분이 부족합니다.", "body"))
    if not re.search(r"공감|댓글|이웃", content):
        issues.append(_issue("NAVER_ENGAGEMENT", "info", "공감·댓글 등 독자 참여 문구가 없습니다.", "ending"))
    if len(tags.split()) < 5:
        issues.append(_issue("NAVER_TAGS", "warning", "태그를 5개 이상 권장합니다.", "tags"))
    return issues


def _tistory(content: str, meta: str, tags: str, language: str = "한국어") -> list[Issue]:
    issues = _common(content, meta, tags, language)
    if not re.search(r"## .+\n[\s\S]+### ", content):
        issues.append(_issue("TISTORY_HEADING_HIERARCHY", "warning", "H2 아래 H3 계층이 부족합니다.", "body"))
    if not re.search(r"\|.+\|", content):
        issues.append(_issue("TISTORY_TABLE", "info", "비교·요약 표가 없습니다.", "body"))
    if not re.search(r"```|`[^`]+`", content):
        issues.append(_issue("TISTORY_CODE", "info", "코드/설정 주제라면 코드 표시를 추가하세요.", "body"))
    if len(meta) < 80:
        issues.append(_issue("TISTORY_META", "warning", "메타 설명은 80~160자를 권장합니다.", "meta"))
    if not re.search(r"FAQ|Q&A|자주 묻는|질문", content, re.I):
        issues.append(_issue("TISTORY_FAQ", "warning", "FAQ/Q&A 구조가 없습니다.", "qa"))
    return issues


def _blogspot(content: str, meta: str, tags: str, language: str = "한국어") -> list[Issue]:
    issues = _common(content, meta, tags, language)
    if not re.search(r"결론|요약|한눈에|정리", content[:2500], re.I):
        issues.append(_issue("BLOGSPOT_SUMMARY", "warning", "초반 요약 또는 결론 먼저 섹션을 권장합니다.", "intro"))
    if not re.search(r"FAQ|Q&A|자주 묻는 질문", content, re.I):
        issues.append(_issue("BLOGSPOT_FAQ", "warning", "FAQ 구조가 없습니다.", "qa"))
    if not re.search(r"\b[A-Za-z]{2,}\b", content):
        issues.append(_issue("BLOGSPOT_ENGLISH_GLOSS", "info", "핵심 용어 영문 병기가 없습니다.", "body"))
    if len(tags.split()) < 3:
        issues.append(_issue("BLOGSPOT_TAGS", "warning", "태그를 3개 이상 권장합니다.", "tags"))
    if not re.search(r"subscribe|구독", content, re.I):
        issues.append(_issue("BLOGSPOT_SUBSCRIBE", "info", "구독 유도 문구가 없습니다.", "ending"))
    return issues


def _wordpress(content: str, meta: str, tags: str, language: str = "한국어") -> list[Issue]:
    issues = _common(content, meta, tags, language)
    if not re.search(r"## .+\n[\s\S]+### ", content):
        issues.append(_issue("WP_HEADING_HIERARCHY", "warning", "H2 아래 H3 계층이 부족합니다.", "body"))
    if len(meta) < 80:
        issues.append(_issue("WP_META", "warning", "메타 설명은 80~160자를 권장합니다.", "meta"))
    if not re.search(r"\[[^\]]+\]\([^)]+\)", content):
        issues.append(_issue("WP_LINKS", "warning", "내부·참고 링크가 없습니다.", "body"))
    if not re.search(r"다음 글|다음 편|관련 글", content):
        issues.append(_issue("WP_SERIES_LINK", "info", "다음 글·관련 글 회유 문구가 없습니다.", "ending"))
    if not re.search(r"구독|뉴스레터|메일로 받", content):
        issues.append(_issue("WP_SUBSCRIBE", "info", "이메일 구독 유도 문구가 없습니다.", "ending"))
    return issues


_CHECKERS: dict[str, Callable[[str, str, str], list[Issue]]] = {
    "네이버": _naver,
    "티스토리": _tistory,
    "블로그스팟": _blogspot,
    "워드프레스": _wordpress,
}


def validate_platform(platform: str, content: str, meta: str = "", tags: str = "", language: str = "한국어") -> dict:
    """Return a stable, JSON-serialisable validation report."""
    if platform not in _CHECKERS:
        raise ValueError(f"Unsupported platform: {platform}")
    issues = _CHECKERS[platform](content, meta, tags, language)
    errors = sum(i.severity == "error" for i in issues)
    warnings = sum(i.severity == "warning" for i in issues)
    score = max(0, 100 - errors * 25 - warnings * 5)
    verdict = "BLOCK" if errors else ("FIX" if warnings else "PASS")
    return {
        "platform": platform,
        "verdict": verdict,
        "score": score,
        "errors": errors,
        "warnings": warnings,
        "issues": [asdict(i) for i in issues],
    }
