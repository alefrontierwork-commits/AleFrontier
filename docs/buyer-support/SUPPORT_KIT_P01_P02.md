# 구매자 지원 키트 — 1번 Data Cleaning Toolkit · 2번 Budget & Expense Tracker

**상태:** 사람 검토 전 내부 초안 (2026-10-19). 게시된 약관이나 마켓 지원 약속이 아니다. 환불·지원 문구는 판매 플랫폼을 정한 뒤 그 플랫폼 정책에 맞춰 다시 검토한다.

근거 문서: [01 Quick Start](../../products/01-data-cleaning-toolkit/QUICK_START.md), [01 범위](../../products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md), [02 지원 초안](../../products/02-budget-tracker/BUYER_SUPPORT_DRAFT.md). 아래 답변에 이 문서들에 없는 기능 약속을 추가하지 않는다.

Notion 일정 대응: 10/15 FAQ 통합 · 10/16 AI 1차 문의 응답 템플릿 · 10/17 주문→파일 전달 모의 실행 · 10/19 다운로드 실패·오류·범위 밖 대응문.

---

## 1. 통합 FAQ (10/15)

공통 질문은 한 번만 답하고, 제품별 질문은 해당 문서로 보낸다. 구매자용 문장은 영어로 쓴다.

### 공통

| # | Question | Answer |
|---|---|---|
| C1 | Does the file upload my data to you? | No. Both products run inside your own copy of the workbook. Nothing is sent to AleFrontier. |
| C2 | Excel or Google Sheets? | Both open as `.xlsx`. The optional Apps Script (`.gs`) only works in a Google Sheets copy. Check the result in your own app before relying on it, because apps can render charts and formulas differently. |
| C3 | Do I need the Apps Script? | No. The formulas work without it. The script adds convenience actions (Toolkit: *Run Cleaning*; Tracker: *Add Transaction*). |
| C4 | Are the sample rows real people? | No. All sample names, emails, amounts and IDs are invented. Delete them once you have looked at the example. |
| C5 | What should I send when asking for help? | A description, the product name and version, and a screenshot with personal data removed — or a small invented example. Never send passwords, bank exports or customer lists. |
| C6 | Can you customize it for me? | Custom rules, mappings, integrations and new features are not included. They need a separate written scope and price first. |

### 1번 Data Cleaning Toolkit

| # | Question | Answer |
|---|---|---|
| T1 | Why is my date marked for review? | `Settings` is on `REVIEW` (the safe default), so a date with two valid readings such as `09/01/2026` is left unchanged. Choose `MM/DD` or `DD/MM` for the whole table, or fix those cells by hand. |
| T2 | How many rows? | Formula QA flags cover 1,000 data rows (rows 2–1001). For more, use the Google Sheets script; rows past 1001 get no formula flag. |
| T3 | `QA Flag` shows errors after I edited columns. | Hidden helper columns L:AK drive the flag. Restore them from a fresh copy of the downloaded file. |
| T4 | Does it merge near-duplicates or fix addresses? | No. Duplicate detection is exact `OrderID` only. Fuzzy matching, SKU matching and address cleanup are out of scope. |

### 2번 Budget & Expense Tracker

The ten FAQs in [BUYER_SUPPORT_DRAFT.md](../../products/02-budget-tracker/BUYER_SUPPORT_DRAFT.md) stay authoritative (category edits, `REVIEW` flags, month selector `Dashboard!B3` vs `Monthly Summary!B4`, *Income Left* meaning, 999-row limit). Do not duplicate them here; link or paste from that file.

---

## 2. 1차 문의 응답 템플릿 (10/16)

AI가 초안을 쓰고 **사람이 확인한 뒤 보낸다**. 자동 발송하지 않는다.

### 분류 규칙

| 분류 | 신호 | 처리 |
|---|---|---|
| A. 접근·다운로드 | "can't download", "link expired", "file won't open" | 템플릿 3-1, 3-2 |
| B. 사용법 | 기능 위치, 설정 질문 | 위 FAQ 번호를 찾아 답 |
| C. 결함 의심 | 수식 오류, 잘못된 합계, 스크립트 오류 메시지 | 템플릿 3-3. 재현되면 결함으로 기록 |
| D. 범위 밖 | 맞춤 제작, 연동, 데이터 대신 정리 | 템플릿 3-4 |
| E. 환불·결제 | refund, charge, cancel | 사람에게 넘김. AI 초안 금지 |
| F. 민감정보 포함 | 비밀번호, 고객 명단, 계좌가 첨부됨 | 템플릿 3-5. 첨부를 열거나 저장하지 않음 |

### AI 초안 작성 프롬프트

```text
You draft a first reply to a buyer of {product}. Use ONLY the facts in the attached
FAQ and Quick Start. If the answer is not there, say you will check and do not guess.
Classify the message as A–F using the table. For E, output only "ESCALATE".
Never promise refunds, deadlines, features or custom work. Never ask for passwords,
bank data or customer lists. Keep it under 120 words, friendly and plain.
Buyer message: {message}
```

### 공통 응답 틀

```text
Hi {name},

Thanks for reaching out about {product}. {one-sentence restatement of the issue}

{answer or next step}

If it still doesn't work, reply with a screenshot (personal data removed) and the
app you're using (Excel version or Google Sheets).

Best,
AleFrontier
```

---

## 3. 다운로드 실패·오류·범위 밖 대응문 (10/19)

### 3-1. 다운로드가 안 될 때

```text
Sorry the download didn't work. Please try the download link from your order page
again in a different browser, and check that a blocker or antivirus didn't quarantine
the .zip. If the link has expired, reply here and I'll arrange a fresh one through
the marketplace. The package contains: {file list}.
```

파일 목록: 1번 = `data_cleaning_toolkit.xlsx`, `cleaning_script.gs`, `QUICK_START.md`. 2번 = `budget_expense_tracker.xlsx`, `budget_tracker_script.gs`, `QUICK_START.md`([패키지 정의](../../products/02-budget-tracker/DELIVERY_PACKAGE.md)).

### 3-2. 파일이 열리지 않을 때

```text
Please extract the .zip first (right-click → Extract All) and open the .xlsx from the
extracted folder, not from inside the zip preview. In Google Sheets, use File → Import
→ Upload. If you see a specific error message, please send a screenshot of it.
```

### 3-3. 결함 의심

```text
Thanks for the detail. To check this, could you send: (1) the cell or tab where the
result looks wrong, (2) what you expected, and (3) a screenshot with personal data
removed? If I can reproduce it with the original file, I'll send a corrected version.
```

내부 처리: 원본 파일에서 재현을 시도한다 → 재현되면 `specs/tasks/TASK-2026-TOOLKIT-ISSUE-REGISTER.md` 같은 이슈 기록에 남긴다 → 수정하고 검증 스크립트를 다시 돌린 뒤 새 버전을 보낸다. 재현되지 않으면 사용 환경(앱·버전)을 묻는다.

### 3-4. 범위 밖 요청

```text
That's a great use case, but it goes beyond what {product} includes — the template
covers {scope sentence}. {Custom mapping / integrations / cleaning your data for you}
would be separate custom work with its own written scope and price. If you'd like,
describe what you need and I'll tell you whether it's something I can quote.
```

견적 제시와 맞춤 작업 착수는 별도 사람 승인 대상이다.

### 3-5. 민감정보가 첨부됐을 때

```text
Thanks — for your privacy, I haven't opened the attachment. Please don't send customer
lists, bank exports or passwords. A screenshot with names and numbers blurred, or a
few invented rows that show the same problem, is all I need.
```

---

## 4. 주문 접수부터 파일 전달까지 모의 실행 (10/17, 2026-10-19 수행)

실제 주문·결제·발송 없이 로컬에서만 수행했다. 로그: [mock-delivery.txt](../../reports/2026-10-19-due-work/logs/mock-delivery.txt)

| 단계 | 1번 Toolkit | 3번 Ecommerce Dashboard | 2번 Tracker |
|---|---|---|---|
| 패키지 빌드 | `build_delivery_package.py` 재실행, 종료 0 | 기존 `dist/` ZIP 사용 | **구매자 ZIP 없음** |
| 제품 검증 | `verify_product.py` PASS | `verify_product.py` PASS | `verify_portfolio_source.py` PASS |
| ZIP 무결성(CRC) | OK | OK | — |
| 새 폴더에 압축 해제 후 워크북 열기 | 5개 탭 열림 | 5개 탭 열림 | — |
| 내부 파일 유출 | 없음 | 없음 | — |

**발견:** 2번에는 1·3번 같은 `build_delivery_package.py`와 `DELIVERY_PACKAGE.md`가 없었다.

**해소 (2026-10-19 같은 날):** [DELIVERY_PACKAGE.md](../../products/02-budget-tracker/DELIVERY_PACKAGE.md)와 `build_delivery_package.py`를 추가했다. 빌드 직후 빈 폴더에 다시 풀어 CRC·파일 3개 일치·원본 대조·워크북 5개 탭·Apps Script `onOpen`을 확인한다. 추가 파일·오래된 파일·누락 파일 3가지 실패 사례가 모두 걸러지는 것을 확인했고, `scripts/verify.ps1`에 이 검사를 넣어 종료 0을 확인했다.

## 남은 사람 몫

- 판매 플랫폼·환불·지원 채널 결정 후 3절 문구 확정
- 실제 마켓 메시지 기능에서 다운로드 재발급 절차 확인
- 2번 구매자 ZIP 구성(위 3개 파일) 승인
