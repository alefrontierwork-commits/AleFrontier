#!/bin/bash
set -x
declare -a TOPICS=(
"[Day 1] PostgreSQL 설치, 샘플 DB 적재, psql 접속 확인"
"[Day 1-B 용어정리형] PostgreSQL 설치, 샘플 DB 적재, psql 접속 확인"
"[Day 2] SELECT / WHERE / ORDER BY / LIMIT — 쿼리 20개"
"[Day 2-B Q&A형] SELECT / WHERE / ORDER BY / LIMIT — 쿼리 20개"
"[Day 3] 집계 GROUP BY / HAVING — 쿼리 15개"
"[Day 3-B 코드스니펫형] 집계 GROUP BY / HAVING — 쿼리 15개"
)
for t in "${TOPICS[@]}"; do
  echo "=================================================="
  echo "START: $t"
  echo "=================================================="
  python blog_generator.py -c 9 -t "$t" -p 티스토리 -l 한국어
  echo "DONE: $t"
done
