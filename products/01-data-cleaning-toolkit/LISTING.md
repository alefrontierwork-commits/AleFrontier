# Gig 리스팅 초안 - Data Cleaning Toolkit

## 제목 (범용 키워드로 노출)
Excel & CSV Data Cleaning Toolkit — Remove Duplicates, Fix Dates & Missing Fields Instantly

## 카테고리 / 태그
Data > Data Cleaning / Data Entry
excel cleanup, csv cleaning, data cleaning template, data entry, spreadsheet automation

## 제품 범위

현재 v1은 재사용 가능한 단일 다운로드 템플릿이다. 가격·패키지·번들·화상 안내는
외부 판매 전 별도 사람 승인이 필요한 미확정 항목이며, 이 파일은 제공하지 않는
다채널 주문 병합 프리셋이나 SKU 중복 매칭을 약속하지 않는다. 확정 범위는
`PRODUCT_SCOPE.md`를 따른다.

## 설명 초안

```
Messy Excel or CSV data? This toolkit flags and fixes it in minutes — no
formulas to write, no macros to debug.

WHAT IT CATCHES
- Duplicate order/record IDs
- Missing name or email fields
- Negative quantities that don't match a Returned/Cancelled status
- Dates in mixed formats (2026-01-05, 01/06/2026, 6-Jan-26...)
- Ambiguous numeric dates — kept unchanged and marked in the Cleaned tab for
  correction to YYYY-MM-DD instead of silently guessing wrong

HOW IT WORKS
1. Paste your data into the Input tab
2. The QA Flag column tells you what's wrong, row by row
3. Optional Google Sheets automation produces a clean copy + a change summary

WHAT YOU GET
- Excel-compatible QA workbook, designed for Google Sheets
- Optional Apps Script automation for Google Sheets (one-time setup)
- No external data upload: your file stays in your own workbook
- Reusable on any future file — buy once, use forever
- See PRODUCT_SCOPE.md for supported inputs and explicit exclusions
```

## 데모 데이터

`data_cleaning_toolkit.xlsx`의 Input 탭에 이미 33행의 합성 샘플 데이터가 들어있음
(UCI Online Retail / Olist / Superstore 패턴 참고, 실제 고객 데이터 아님).
Before/After 스크린샷은 이 샘플로 찍으면 됨 — 개인정보 노출 위험 없음.
