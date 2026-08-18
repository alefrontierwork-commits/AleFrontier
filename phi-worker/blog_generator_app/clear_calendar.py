# ============================================================
# 노션 업로드 일정 캘린더 전체 삭제 스크립트
# 실행: python clear_calendar.py
# ============================================================

import json
import urllib.request
import urllib.error

CALENDAR_DB_ID = "2acae940862481a7a230d7b63fdf96e3"
NOTION_API     = "https://api.notion.com/v1"
NOTION_VERSION = "2022-06-28"


def _req(method, endpoint, token, body=None):
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(
        f"{NOTION_API}/{endpoint}", data=data, method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Notion-Version": NOTION_VERSION,
        }
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read())


def get_all_pages(token):
    """캘린더 DB의 모든 페이지 ID 수집"""
    pages = []
    cursor = None
    while True:
        body = {"page_size": 100}
        if cursor:
            body["start_cursor"] = cursor
        result = _req("POST", f"databases/{CALENDAR_DB_ID}/query", token, body)
        pages.extend(r["id"] for r in result.get("results", []))
        if not result.get("has_more"):
            break
        cursor = result.get("next_cursor")
    return pages


def archive_page(token, page_id):
    """페이지 아카이브(삭제)"""
    req = urllib.request.Request(
        f"{NOTION_API}/pages/{page_id}",
        data=json.dumps({"archived": True}).encode(),
        method="PATCH",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Notion-Version": NOTION_VERSION,
        }
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read())


def main():
    print("=" * 50)
    print("노션 업로드 일정 캘린더 전체 삭제")
    print("=" * 50)
    
    # 토큰 로드 (환경변수 → .env → 레거시 파일)
    from notion_sync import load_token
    token = load_token()
    if token:
        print("토큰 로드 완료")
    else:
        token = input("Notion Integration 토큰 입력 (secret_...): ").strip()
    
    if not token:
        print("❌ 토큰이 없습니다.")
        return

    print("\n📋 캘린더 항목 조회 중...")
    try:
        page_ids = get_all_pages(token)
    except Exception as e:
        print(f"❌ 조회 실패: {e}")
        print("💡 데이터베이스에 Integration 연결이 필요합니다.")
        print("   노션 > 블로그 글 관리 페이지 > ··· > 연결 > 통합 추가")
        return

    total = len(page_ids)
    if total == 0:
        print("✅ 이미 비어 있습니다.")
        return

    print(f"총 {total}개 항목 발견")
    confirm = input(f"\n정말 {total}개를 모두 삭제할까요? (yes 입력): ")
    if confirm.strip().lower() != "yes":
        print("취소됨")
        return

    print("\n🗑  삭제 중...")
    success = 0
    for i, pid in enumerate(page_ids, 1):
        try:
            archive_page(token, pid)
            print(f"  [{i}/{total}] ✅ {pid}")
            success += 1
        except Exception as e:
            print(f"  [{i}/{total}] ❌ {pid} — {e}")

    print(f"\n완료: {success}/{total}개 삭제됨")


if __name__ == "__main__":
    main()
