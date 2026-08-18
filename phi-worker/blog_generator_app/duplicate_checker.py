# ============================================================
# 중복 방지 모듈
# 기능 1: 블로그 URL 크롤링 → 게시된 글 제목 수집
# 기능 2: 로컬 DB(JSON)에 저장
# 기능 3: 새 주제와 기존 글 유사도 비교
# ============================================================

import json
import re
import urllib.request
import urllib.error
from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent / "published_posts.json"  # 크롤링 결과 저장 파일
SIMILARITY_THRESHOLD = 0.5              # 50% 이상 겹치면 중복 경고


# ══════════════════════════════════════════════════════════
# HTML 파서 (제목 태그 추출)
# ══════════════════════════════════════════════════════════

class TitleParser(HTMLParser):
    """HTML에서 <title>, <h2>, <h3>, <a> 태그 텍스트 추출"""

    def __init__(self):
        super().__init__()
        self.titles   = []
        self._in_tag  = False
        self._tag     = ""
        self._buf     = ""
        self._target  = {"title", "h2", "h3"}

    def handle_starttag(self, tag, attrs):
        if tag in self._target:
            self._in_tag = True
            self._tag    = tag
            self._buf    = ""

    def handle_endtag(self, tag):
        if self._in_tag and tag == self._tag:
            text = self._buf.strip()
            if text and len(text) > 4:
                self.titles.append(text)
            self._in_tag = False
            self._buf    = ""

    def handle_data(self, data):
        if self._in_tag:
            self._buf += data


# ══════════════════════════════════════════════════════════
# 크롤링 함수 (플랫폼별)
# ══════════════════════════════════════════════════════════

def _fetch_html(url: str, timeout: int = 10) -> str:
    """URL에서 HTML 가져오기"""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
        )
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            charset = "utf-8"
            ct = resp.headers.get("Content-Type", "")
            if "charset=" in ct:
                charset = ct.split("charset=")[-1].strip()
            return resp.read().decode(charset, errors="ignore")
    except Exception as e:
        raise RuntimeError(f"크롤링 실패: {url}\n{e}")


def _clean(text: str) -> str:
    """공백·특수문자 정리"""
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s가-힣]", "", text)
    return text.strip()


def _parse_rss_titles(xml: str) -> list[str]:
    """RSS/Atom XML에서 <title> 태그 제목 추출 (첫 번째 블로그 이름 제외)"""
    found = re.findall(r"<title[^>]*>(.*?)</title>", xml, re.DOTALL | re.IGNORECASE)
    titles = []
    for t in found[1:]:  # 첫 번째는 채널/블로그 이름
        # CDATA 제거
        t = re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", t, flags=re.DOTALL)
        clean = _clean(re.sub(r"<[^>]+>", "", t))
        if clean and len(clean) > 2 and clean not in titles:
            titles.append(clean)
    return titles


def crawl_blog(url: str) -> list[str]:
    """
    블로그 URL을 크롤링해서 글 제목 목록 반환.
    지원 플랫폼: 네이버 블로그, 티스토리, 블로그스팟/Blogger
    """
    url = url.rstrip("/")
    titles = []

    # ── 네이버 블로그 ─────────────────────────────────────
    # 네이버는 JS 렌더링 SPA라 HTML 파싱 불가 → RSS 피드 사용
    if "blog.naver.com" in url:
        # URL에서 블로그 ID 추출 (https://blog.naver.com/아이디)
        m = re.search(r"blog\.naver\.com/([^/?#]+)", url)
        if m:
            blog_id = m.group(1)
            rss_url = f"https://rss.blog.naver.com/{blog_id}"
            try:
                xml = _fetch_html(rss_url)
                titles = _parse_rss_titles(xml)
            except RuntimeError:
                pass

        # RSS 실패 시 HTML 방식 시도 (백업)
        if not titles:
            for page in range(1, 4):
                list_url = f"{url}?page={page}"
                try:
                    html = _fetch_html(list_url)
                except RuntimeError:
                    break
                found = re.findall(
                    r'<span[^>]*class="[^"]*title[^"]*"[^>]*>(.*?)</span>',
                    html, re.DOTALL
                )
                found += re.findall(
                    r'<div[^>]*class="[^"]*blog_title[^"]*"[^>]*>(.*?)</div>',
                    html, re.DOTALL
                )
                for t in found:
                    clean = _clean(re.sub(r"<[^>]+>", "", t))
                    if clean and clean not in titles:
                        titles.append(clean)

    # ── 티스토리 ──────────────────────────────────────────
    # 티스토리도 동적 렌더링 → RSS 피드 사용
    elif "tistory.com" in url:
        base = url.split("?")[0]
        for feed_path in ["/rss", "/feed"]:
            rss_url = base + feed_path
            try:
                xml = _fetch_html(rss_url)
                titles = _parse_rss_titles(xml)
                if titles:
                    break
            except RuntimeError:
                continue

        # RSS 실패 시 HTML 방식 시도 (백업)
        if not titles:
            for page in range(1, 4):
                list_url = f"{base}?page={page}"
                try:
                    html = _fetch_html(list_url)
                except RuntimeError:
                    break
                found = re.findall(
                    r'<a[^>]*class="[^"]*link[^"]*"[^>]*>(.*?)</a>',
                    html, re.DOTALL
                )
                found += re.findall(
                    r'<h\d[^>]*class="[^"]*tit[^"]*"[^>]*>(.*?)</h\d>',
                    html, re.DOTALL
                )
                for t in found:
                    clean = _clean(re.sub(r"<[^>]+>", "", t))
                    if clean and len(clean) > 4 and clean not in titles:
                        titles.append(clean)

    # ── 블로그스팟 / Blogger (draft.blogger.com 포함) ─────
    elif "blogspot.com" in url or "blogger.com" in url:
        # draft.blogger.com URL이면 공개 블로그 URL을 직접 알 수 없으므로
        # Blogger API v3 Atom 피드 형태로 시도
        # 공개 blogspot URL이면: {url}/feeds/posts/default?max-results=100
        if "blogspot.com" in url:
            public_url = url.split("?")[0]
            # Atom 피드
            feed_url = public_url + "/feeds/posts/default?max-results=100"
            try:
                xml = _fetch_html(feed_url)
                titles = _parse_rss_titles(xml)
            except RuntimeError:
                pass
            # HTML 파싱 (백업)
            if not titles:
                try:
                    html = _fetch_html(public_url)
                    parser = TitleParser()
                    parser.feed(html)
                    for t in parser.titles:
                        clean = _clean(t)
                        if clean and clean not in titles:
                            titles.append(clean)
                except RuntimeError:
                    pass
        else:
            # draft.blogger.com: 관리자 페이지 URL → 공개 블로그에 직접 접근 불가
            # HTML에서 블로그 공개 URL 힌트 추출 시도
            try:
                html = _fetch_html(url)
                # 블로그스팟 공개 URL 패턴 탐색
                blogspot_urls = re.findall(
                    r'https?://[\w-]+\.blogspot\.com', html
                )
                if blogspot_urls:
                    public_url = blogspot_urls[0].rstrip("/")
                    feed_url = public_url + "/feeds/posts/default?max-results=100"
                    try:
                        xml = _fetch_html(feed_url)
                        titles = _parse_rss_titles(xml)
                    except RuntimeError:
                        pass
            except RuntimeError:
                pass

    # ── 일반 (HTML 파서 사용) ─────────────────────────────
    else:
        try:
            html = _fetch_html(url)
            parser = TitleParser()
            parser.feed(html)
            for t in parser.titles:
                clean = _clean(t)
                if clean and clean not in titles:
                    titles.append(clean)
        except RuntimeError:
            pass

    return titles


# ══════════════════════════════════════════════════════════
# 로컬 DB 관리
# ══════════════════════════════════════════════════════════

def load_db() -> dict:
    """DB 파일 불러오기"""
    if DB_PATH.exists():
        with open(DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"blogs": {}, "last_updated": ""}


def save_db(db: dict):
    """DB 파일 저장"""
    db["last_updated"] = datetime.now().isoformat()
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)


def update_blog_db(blog_name: str, url: str) -> tuple[int, list[str]]:
    """
    블로그를 크롤링해서 DB 업데이트.
    반환: (새로 추가된 글 수, 추가된 제목 목록)
    """
    db = load_db()
    existing = set(db["blogs"].get(blog_name, {}).get("titles", []))

    new_titles = crawl_blog(url)
    added = [t for t in new_titles if t not in existing]

    db["blogs"][blog_name] = {
        "url": url,
        "titles": list(existing | set(new_titles)),
        "last_crawled": datetime.now().isoformat(),
    }
    save_db(db)
    return len(added), added


def get_all_titles() -> list[str]:
    """DB에 저장된 모든 블로그의 글 제목 목록 반환"""
    db = load_db()
    all_titles = []
    for blog_data in db["blogs"].values():
        all_titles.extend(blog_data.get("titles", []))
    return list(set(all_titles))


def add_title_manually(title: str):
    """제목 수동 추가"""
    db = load_db()
    if "manual" not in db["blogs"]:
        db["blogs"]["manual"] = {"url": "", "titles": [], "last_crawled": ""}
    if title not in db["blogs"]["manual"]["titles"]:
        db["blogs"]["manual"]["titles"].append(title)
    save_db(db)


def add_generated_title(title: str):
    """생성 완료된 글(미게시 초안) 제목 등록 — 이후 중복 검사에 포함됨"""
    db = load_db()
    if "generated" not in db["blogs"]:
        db["blogs"]["generated"] = {"url": "", "titles": [], "last_crawled": ""}
    if title not in db["blogs"]["generated"]["titles"]:
        db["blogs"]["generated"]["titles"].append(title)
        save_db(db)


# ══════════════════════════════════════════════════════════
# 유사도 계산
# ══════════════════════════════════════════════════════════

def _tokenize(text: str) -> set[str]:
    """텍스트를 단어 집합으로 분리 (2글자 이상)"""
    words = re.findall(r"[가-힣a-zA-Z0-9]{2,}", text)
    return set(w.lower() for w in words)


def jaccard_similarity(a: str, b: str) -> float:
    """자카드 유사도 계산 (0.0 ~ 1.0)"""
    set_a = _tokenize(a)
    set_b = _tokenize(b)
    if not set_a or not set_b:
        return 0.0
    intersection = set_a & set_b
    union        = set_a | set_b
    return len(intersection) / len(union)


def check_duplicate(new_topic: str, threshold: float = SIMILARITY_THRESHOLD) -> list[dict]:
    """
    새 주제가 기존 글과 중복되는지 검사.
    반환: 유사도가 threshold 이상인 기존 글 목록 (유사도 내림차순)
    """
    all_titles = get_all_titles()
    results = []

    for title in all_titles:
        score = jaccard_similarity(new_topic, title)
        if score >= threshold:
            results.append({"title": title, "similarity": round(score * 100)})

    results.sort(key=lambda x: x["similarity"], reverse=True)
    return results


def is_duplicate(new_topic: str, threshold: float = SIMILARITY_THRESHOLD) -> bool:
    """중복 여부만 반환 (True/False)"""
    return len(check_duplicate(new_topic, threshold)) > 0
