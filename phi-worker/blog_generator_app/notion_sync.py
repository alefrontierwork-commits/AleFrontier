# ============================================================
# 노션 연동 모듈
# 기능 1: 블로그 글 관리 데이터베이스에 글 추가
# 기능 2: 업로드 일정 캘린더에 날짜 항목 추가 + 자동 연결
# ============================================================

import os
import json
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

# ── 노션 데이터베이스 ID ──────────────────────────────────
BLOG_DB_ID     = "35dae940862480929601c1c64bdb6d1b"  # 블로그 글 관리 데이터베이스
CALENDAR_DB_ID = "2acae940862481a7a230d7b63fdf96e3"  # 업로드 일정 캘린더
NOTION_VERSION = "2022-06-28"
NOTION_API     = "https://api.notion.com/v1"

# 앱 폴더 (실행 위치와 무관하게 고정)
_APP_DIR = Path(__file__).resolve().parent


# ══════════════════════════════════════════════════════════
# 토큰 관리
# ══════════════════════════════════════════════════════════

def _load_env_file(key: str) -> str:
    """.env 파일에서 KEY=VALUE 형식으로 값 읽기 (외부 의존성 없음)"""
    env_path = _APP_DIR / ".env"
    if not env_path.exists():
        return ""
    try:
        for raw in env_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, _, v = line.partition("=")
            if k.strip() == key:
                # 양쪽 따옴표 제거
                return v.strip().strip('"').strip("'")
    except Exception:
        pass
    return ""


def load_token() -> str:
    """노션 토큰 불러오기 (우선순위: 환경변수 -> .env)"""
    # 1) 환경변수 우선
    token = os.environ.get("NOTION_TOKEN", "")
    if token:
        return token
    # 2) 앱 폴더의 .env
    return _load_env_file("NOTION_TOKEN")


def save_token(token: str):
    """평문 파일 저장은 지원하지 않는다. (비밀값은 읽기 전용)"""
    raise NotImplementedError(
        "토큰은 코드로 저장하지 않습니다.\n"
        "환경변수 NOTION_TOKEN 또는 앱 폴더의 .env 에 직접 설정하세요.\n"
        "  PowerShell 영구 설정:\n"
        "    [Environment]::SetEnvironmentVariable('NOTION_TOKEN','<토큰>','User')"
    )


# ══════════════════════════════════════════════════════════
# API 호출 공통 함수
# ══════════════════════════════════════════════════════════

def _api_call(method: str, endpoint: str, token: str, body: dict = None) -> dict:
    url = f"{NOTION_API}/{endpoint}"
    data = json.dumps(body).encode("utf-8") if body else None
    req = urllib.request.Request(
        url, data=data, method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Notion-Version": NOTION_VERSION,
        }
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body_text = e.read().decode("utf-8")
        raise RuntimeError(f"Notion API 오류 {e.code}: {body_text}")


# ══════════════════════════════════════════════════════════
# 노션 연동 함수
# ══════════════════════════════════════════════════════════

def validate_token(token: str) -> bool:
    """토큰 유효성 확인"""
    try:
        _api_call("GET", "users/me", token)
        return True
    except Exception:
        return False


def add_to_blog_db(token: str, title: str, category: str, output_path: str) -> str:
    """
    블로그 글 관리 DB에 새 항목 추가.
    반환: 생성된 페이지 ID
    """
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    body = {
        "parent": {"database_id": BLOG_DB_ID},
        "properties": {
            "Name": {
                "title": [{"text": {"content": title}}]
            },
            "Keyword": {
                "rich_text": [{"text": {"content": category}}]
            },
            "status": {
                "status": {"name": "시작 전"}
            },
            "Output Path": {
                "rich_text": [{"text": {"content": output_path}}]
            },
            "Created At Text": {
                "rich_text": [{"text": {"content": now_str}}]
            },
        }
    }
    result = _api_call("POST", "pages", token, body)
    return result["id"]


def add_to_calendar(token: str, title: str, blog_page_id: str, date_str: str = None) -> str:
    """
    업로드 일정 캘린더에 항목 추가 + 블로그 글 관리 DB와 연결.
    반환: 생성된 캘린더 페이지 ID
    """
    if date_str is None:
        date_str = datetime.now().strftime("%Y-%m-%d")

    body = {
        "parent": {"database_id": CALENDAR_DB_ID},
        "properties": {
            "이름": {
                "title": [{"text": {"content": title}}]
            },
            "글 제목": {
                "rich_text": [{"text": {"content": title}}]
            },
            "날짜": {
                "date": {"start": date_str}
            },
            "관련 글": {
                "relation": [{"id": blog_page_id}]
            },
        }
    }
    result = _api_call("POST", "pages", token, body)
    return result["id"]


def sync_post_to_notion(title: str, category: str, output_path: str) -> dict:
    """
    글 생성 후 노션에 동기화하는 통합 함수.
    반환: {"blog_page_id": ..., "calendar_page_id": ..., "date": ...}
    """
    token = load_token()
    if not token:
        raise RuntimeError("노션 토큰이 설정되지 않았습니다.\n블로그 관리 탭 > 노션 설정에서 토큰을 입력해주세요.")

    date_str = datetime.now().strftime("%Y-%m-%d")

    # 1. 블로그 글 관리 DB에 추가
    blog_page_id = add_to_blog_db(token, title, category, output_path)

    # 2. 업로드 일정 캘린더에 추가 + 연결
    calendar_page_id = add_to_calendar(token, title, blog_page_id, date_str)

    return {
        "blog_page_id": blog_page_id,
        "calendar_page_id": calendar_page_id,
        "date": date_str,
    }
