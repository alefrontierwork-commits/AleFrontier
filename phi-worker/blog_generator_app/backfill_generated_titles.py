# ============================================================
# 백필 스크립트: 기존에 생성해둔 글 제목을 중복 DB에 일괄 등록
# logs/*.json 의 생성 기록에서 전체 제목을 읽어
# published_posts.json 의 "generated" 버킷에 추가한다.
# 여러 번 실행해도 안전 (이미 있는 제목은 건너뜀)
# 실행: python backfill_generated_titles.py
# ============================================================

import json
import sys
from pathlib import Path

# Windows 콘솔(cp949)에서 특수문자 출력 오류 방지
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from duplicate_checker import load_db, save_db

LOG_DIR = Path("logs")


def main():
    topics = []
    for log_file in sorted(LOG_DIR.glob("*.json")):
        try:
            entries = json.loads(log_file.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            print(f"⚠ 로그 파일 파싱 실패, 건너뜀: {log_file.name}")
            continue
        for e in entries:
            # file 경로가 있으면 실제로 글이 저장된 기록
            if e.get("file") and e.get("topic"):
                topics.append(e["topic"])

    # 순서 유지하며 중복 제거
    unique = list(dict.fromkeys(topics))

    db = load_db()
    if "generated" not in db["blogs"]:
        db["blogs"]["generated"] = {"url": "", "titles": [], "last_crawled": ""}
    existing = set(db["blogs"]["generated"]["titles"])

    added = [t for t in unique if t not in existing]
    db["blogs"]["generated"]["titles"].extend(added)
    save_db(db)

    print(f"로그에서 찾은 생성 글: {len(unique)}개")
    print(f"새로 등록: {len(added)}개 (기존 {len(existing)}개)")
    for t in added:
        print(f"  + {t}")


if __name__ == "__main__":
    main()
