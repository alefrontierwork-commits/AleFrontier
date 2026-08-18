# ============================================================
# 블로그 인기글 조회수 수집 모듈
#
# 네이버  : 수동 입력 (API 없음) → JSON 저장
# 티스토리: RSS 파싱 → 개별 포스트 페이지 스크래핑
# 블로그스팟: Google Blogger API v3 (API 키 필요)
# ============================================================

import json
import re
import urllib.request
import urllib.error
import urllib.parse
from pathlib import Path

STATS_FILE = Path(__file__).resolve().parent / "blog_stats.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "ko-KR,ko;q=0.9",
}


# ══════════════════════════════════════════════════════════
# 저장소
# ══════════════════════════════════════════════════════════

def load_stats() -> dict:
    if STATS_FILE.exists():
        with open(STATS_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {
        "naver":    [],   # [{"title": "", "views": 0, "url": ""}]
        "tistory":  [],
        "blogspot": [],
        "settings": {"tistory_blog": "", "blogspot_url": "", "blogspot_api_key": ""},
    }


def save_stats(data: dict):
    with open(STATS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_settings() -> dict:
    return load_stats().get("settings", {})


def save_settings(tistory_blog: str = "", blogspot_url: str = "", blogspot_api_key: str = ""):
    data = load_stats()
    data["settings"] = {
        "tistory_blog":     tistory_blog,
        "blogspot_url":     blogspot_url,
        "blogspot_api_key": blogspot_api_key,
    }
    save_stats(data)


# ══════════════════════════════════════════════════════════
# 네이버 — 수동 입력
# ══════════════════════════════════════════════════════════

def save_naver_manual(posts: list[dict]):
    """
    posts: [{"title": "...", "views": 1234, "url": "..."}, ...]
    조회수 기준 내림차순 정렬 후 상위 10개만 저장
    """
    posts_sorted = sorted(posts, key=lambda x: x.get("views", 0), reverse=True)[:10]
    data = load_stats()
    data["naver"] = posts_sorted
    save_stats(data)
    return posts_sorted


def save_tistory_manual(posts: list[dict]):
    """티스토리 인기글 수동 저장"""
    posts_sorted = sorted(posts, key=lambda x: x.get("views", 0), reverse=True)[:10]
    data = load_stats()
    data["tistory"] = posts_sorted
    save_stats(data)
    return posts_sorted


def save_blogspot_manual(posts: list[dict]):
    """블로그스팟 인기글 수동 저장"""
    posts_sorted = sorted(posts, key=lambda x: x.get("views", 0), reverse=True)[:10]
    data = load_stats()
    data["blogspot"] = posts_sorted
    save_stats(data)
    return posts_sorted


def parse_naver_text(raw: str) -> list[dict]:
    """
    사용자가 붙여넣는 텍스트 파싱.
    지원 형식:
      제목 | 1,234
      제목 1234
      제목\t1234
    """
    posts = []
    for line in raw.strip().splitlines():
        line = line.strip()
        if not line:
            continue

        # "|" 구분
        if "|" in line:
            parts = line.split("|", 1)
            title = parts[0].strip()
            views_str = parts[1].strip() if len(parts) > 1 else "0"
        # 탭 구분
        elif "\t" in line:
            parts = line.split("\t", 1)
            title = parts[0].strip()
            views_str = parts[1].strip() if len(parts) > 1 else "0"
        else:
            # 마지막 숫자를 조회수로
            m = re.search(r"([\d,]+)\s*$", line)
            if m:
                views_str = m.group(1)
                title = line[: m.start()].strip()
            else:
                title = line
                views_str = "0"

        views = int(re.sub(r"[^\d]", "", views_str) or "0")
        posts.append({"title": title, "views": views, "url": ""})

    return posts


# ══════════════════════════════════════════════════════════
# 티스토리 — RSS 파싱 + 조회수 스크래핑
# ══════════════════════════════════════════════════════════

def _fetch_url(url: str, timeout: int = 10) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", errors="ignore")
    except Exception:
        return ""


def fetch_tistory_rss(blog_name: str) -> list[dict]:
    """
    티스토리 RSS에서 최근 포스트 URL + 제목 수집.
    blog_name: 'example' → https://example.tistory.com/rss
    """
    blog_name = blog_name.strip().rstrip("/")
    # 이미 full URL이면 그대로
    if blog_name.startswith("http"):
        base = blog_name.rstrip("/")
    else:
        base = f"https://{blog_name}.tistory.com"

    rss_url = f"{base}/rss"
    xml = _fetch_url(rss_url, timeout=15)
    if not xml:
        return []

    # 제목과 링크 추출
    items = re.findall(
        r"<item>.*?<title><!\[CDATA\[(.*?)\]\]></title>.*?<link>(.*?)</link>.*?</item>",
        xml, re.DOTALL
    )
    if not items:
        # CDATA 없는 형식
        items_raw = re.findall(r"<item>(.*?)</item>", xml, re.DOTALL)
        for raw in items_raw:
            t = re.search(r"<title>(.*?)</title>", raw)
            l = re.search(r"<link>(.*?)</link>", raw)
            if t and l:
                items.append((t.group(1), l.group(1)))

    posts = []
    for title, url in items[:20]:  # 최대 20개 가져와서 조회수 높은 순 정렬
        posts.append({"title": title.strip(), "url": url.strip(), "views": 0})
    return posts


def _scrape_tistory_views(post_url: str) -> int:
    """개별 티스토리 포스트에서 조회수 스크래핑"""
    html = _fetch_url(post_url, timeout=10)
    if not html:
        return 0

    # 티스토리 조회수 선택자 패턴들 (레이아웃마다 다름)
    patterns = [
        r'class=["\']?count_view["\']?[^>]*>\s*([\d,]+)',
        r'조회\s*[:\s]*([\d,]+)',
        r'"viewCount"\s*:\s*(\d+)',
        r'class=["\']?view[_-]?count["\']?[^>]*>([\d,]+)',
        r'data-view-count=["\'](\d+)["\']',
    ]
    for pat in patterns:
        m = re.search(pat, html, re.IGNORECASE)
        if m:
            return int(re.sub(r"[^\d]", "", m.group(1)) or "0")
    return 0


def fetch_tistory_top(blog_name: str, top_n: int = 10,
                       progress_callback=None) -> list[dict]:
    """
    티스토리 블로그 인기글 상위 N개.
    RSS 포스트를 순회하며 조회수를 스크래핑한 뒤 정렬.
    """
    def log(msg):
        if progress_callback:
            progress_callback(msg)

    log(f"  RSS 수집 중... ({blog_name})\n")
    posts = fetch_tistory_rss(blog_name)
    if not posts:
        log("  ❌ RSS 수집 실패\n")
        return []

    log(f"  포스트 {len(posts)}개 발견, 조회수 스크래핑 중...\n")
    for i, post in enumerate(posts, 1):
        views = _scrape_tistory_views(post["url"])
        post["views"] = views
        log(f"  [{i}/{len(posts)}] {post['title'][:30]} — {views:,}회\n")

    posts_sorted = sorted(posts, key=lambda x: x["views"], reverse=True)[:top_n]

    # 저장
    data = load_stats()
    data["tistory"] = posts_sorted
    save_stats(data)

    log(f"  ✅ 티스토리 인기글 {len(posts_sorted)}개 수집 완료\n")
    return posts_sorted


# ══════════════════════════════════════════════════════════
# 블로그스팟 — Google Blogger API v3
# ══════════════════════════════════════════════════════════

def _get_blogger_id(blog_url: str, api_key: str) -> str:
    """블로그 URL → Blogger ID 변환"""
    encoded = urllib.parse.quote(blog_url, safe="")
    url = f"https://www.googleapis.com/blogger/v3/blogs/byurl?url={encoded}&key={api_key}"
    raw = _fetch_url(url, timeout=10)
    if not raw:
        return ""
    try:
        data = json.loads(raw)
        return data.get("id", "")
    except Exception:
        return ""


def fetch_blogspot_top(blog_url: str, api_key: str, top_n: int = 10,
                        progress_callback=None) -> list[dict]:
    """
    Blogger API v3로 블로그스팟 인기글 수집.
    blog_url: 'https://example.blogspot.com'
    api_key: Google Cloud API 키
    """
    def log(msg):
        if progress_callback:
            progress_callback(msg)

    if not api_key:
        log("  ❌ API 키를 입력해주세요\n")
        return []

    log("  블로그 ID 조회 중...\n")
    blog_id = _get_blogger_id(blog_url.strip(), api_key)
    if not blog_id:
        log("  ❌ 블로그 ID 조회 실패 (URL·API 키 확인)\n")
        return []

    log(f"  블로그 ID: {blog_id}\n포스트 목록 수집 중...\n")

    posts_all = []
    page_token = ""
    while len(posts_all) < 50:  # 최대 50개 수집 후 정렬
        url = (
            f"https://www.googleapis.com/blogger/v3/blogs/{blog_id}/posts"
            f"?key={api_key}&maxResults=20&fetchImages=false"
            f"&fields=items(id,title,url,pageViews),nextPageToken"
        )
        if page_token:
            url += f"&pageToken={page_token}"

        raw = _fetch_url(url, timeout=10)
        if not raw:
            break
        try:
            data = json.loads(raw)
        except Exception:
            break

        items = data.get("items", [])
        if not items:
            break

        for item in items:
            views = item.get("pageViews", 0)
            # pageViews가 없을 경우 개별 포스트 API 호출
            if not views:
                post_url = (
                    f"https://www.googleapis.com/blogger/v3/blogs/{blog_id}"
                    f"/posts/{item['id']}?key={api_key}&fields=pageViews"
                )
                raw2 = _fetch_url(post_url, timeout=8)
                try:
                    views = json.loads(raw2).get("pageViews", 0)
                except Exception:
                    views = 0

            posts_all.append({
                "title": item.get("title", ""),
                "url":   item.get("url", ""),
                "views": int(views or 0),
            })

        page_token = data.get("nextPageToken", "")
        if not page_token:
            break

    posts_sorted = sorted(posts_all, key=lambda x: x["views"], reverse=True)[:top_n]

    # 저장
    data_store = load_stats()
    data_store["blogspot"] = posts_sorted
    save_stats(data_store)

    log(f"  ✅ 블로그스팟 인기글 {len(posts_sorted)}개 수집 완료\n")
    return posts_sorted


# ══════════════════════════════════════════════════════════
# 통합 순위 — 전 플랫폼 합산
# ══════════════════════════════════════════════════════════

def get_combined_top(top_n: int = 10) -> list[dict]:
    """저장된 전 플랫폼 데이터를 합쳐 조회수 순 정렬"""
    data = load_stats()
    combined = []
    for platform in ("naver", "tistory", "blogspot"):
        label = {"naver": "네이버", "tistory": "티스토리", "blogspot": "블로그스팟"}[platform]
        for post in data.get(platform, []):
            combined.append({**post, "platform": label})
    return sorted(combined, key=lambda x: x.get("views", 0), reverse=True)[:top_n]
