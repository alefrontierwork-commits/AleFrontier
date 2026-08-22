# Gig 리스팅 초안 - Data Cleaning Toolkit

## 제목 (범용 키워드로 노출, 니치는 Premium에서)
Excel & CSV Data Cleaning Toolkit — Remove Duplicates, Fix Dates & Missing Fields Instantly

## 카테고리 / 태그
Data > Data Cleaning / Data Entry
excel cleanup, csv cleaning, data cleaning template, data entry, spreadsheet automation

## 가격 구조

| Basic $15 | Standard $29 | Premium $49 (이커머스 특화) |
|---|---|---|
| 중복 제거 | 위 전체 | 위 전체 |
| 결측 필드 표시 | + 날짜 포맷 정규화 | + 다채널 주문 병합 프리셋 |
| 즉시 QA 플래그 컬럼 | + Change Log 요약 | + SKU 중복 매칭 |
| 1회 사용 | 재사용 가능 | 재사용 가능 + 사용법 화상 안내 |

**컬렉션 번들**: $59 (전체 상품 통합 오퍼, 평균 단가를 끌어올리는 메인 오퍼)

## 설명 초안

```
Messy Excel or CSV data? This toolkit flags and fixes it in minutes — no
formulas to write, no macros to debug.

WHAT IT CATCHES
- Duplicate order/record IDs
- Missing name or email fields
- Negative quantities that don't match a Returned/Cancelled status
- Dates in mixed formats (2026-01-05, 01/06/2026, 6-Jan-26...)
- Ambiguous dates where day/month order can't be determined from the format
  alone — flagged in the Change Log for a quick manual check instead of
  silently guessing wrong

HOW IT WORKS
1. Paste your data into the Input tab
2. The QA Flag column tells you what's wrong, row by row
3. Optional Google Sheets automation produces a clean copy + a change summary

WHAT YOU GET
- Excel-compatible QA workbook, designed for Google Sheets
- Optional Apps Script automation for Google Sheets (one-time setup)
- No external data upload: your file stays in your own workbook
- Reusable on any future file — buy once, use forever
```

## 데모 데이터

`data_cleaning_toolkit.xlsx`의 Input 탭에 이미 34행의 합성 샘플 데이터가 들어있음
(UCI Online Retail / Olist / Superstore 패턴 참고, 실제 고객 데이터 아님).
Before/After 스크린샷은 이 샘플로 찍으면 됨 — 개인정보 노출 위험 없음.
