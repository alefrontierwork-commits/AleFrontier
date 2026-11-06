# Template buyer support and delivery playbook

Internal draft, 2026-10-19. Use for the Data Cleaning Toolkit and Budget & Expense Tracker. Human review is required before sending. No customer messages have been sent.

## First reply

EN: Thanks for getting in touch. Please tell me the product name/version, the spreadsheet app/version, and the step where the problem occurred. If you can, include the exact error text with personal information removed or a small invented example. Please do not send passwords, access tokens, bank exports or your original customer data. I will first check whether this is an access issue, a reproducible template defect, or a request outside the included scope.

KO: 문의해 주셔서 감사합니다. 상품명·버전, 사용 중인 스프레드시트 앱·버전, 문제가 생긴 단계를 알려 주세요. 개인정보를 제거한 오류 문구나 직접 만든 작은 예제가 있으면 확인에 도움이 됩니다. 비밀번호·접근 토큰·은행 거래 내역·실제 고객 원본은 보내지 마세요. 접근 문제인지, 템플릿에서 재현되는 오류인지, 포함 범위 밖 요청인지 먼저 확인하겠습니다.

## Download or access failure

EN: Please reopen the order's download area while signed into the account used for purchase, and retry the download. If the archive downloads but will not open, keep the original file and tell me its filename, file size and error message. Do not disable browser or operating-system protections. I will compare the file with the release package and use the marketplace's approved delivery or support route if a replacement is needed. Please do not post your order or account details publicly.

KO: 구매에 사용한 계정에서 주문의 다운로드 영역을 다시 열어 내려받기를 시도해 주세요. 파일은 내려받았지만 압축이 열리지 않는다면 원본을 보관하고 파일명·크기·오류 문구를 알려 주세요. 브라우저나 운영체제의 보호 기능은 해제하지 마세요. 배포 패키지와 대조한 뒤 필요한 경우 해당 마켓의 전달·지원 경로로 처리하겠습니다.

## Formula or script error

EN: Save a copy before changing anything. Please share the affected sheet/cell, the exact error, app/version and an invented input that reproduces it. Keep the original formulas in place. For ambiguous dates in the cleaning toolkit, keep REVIEW until the source date convention is known. For the budget tracker, confirm the selected month, category and transaction type. I will reproduce the issue before suggesting a correction; a change will be checked against the same example before delivery.

KO: 수정 전에 사본을 저장해 주세요. 문제가 난 시트·셀, 정확한 오류, 앱·버전과 오류를 재현하는 가상 입력을 알려 주세요. 원래 수식은 지우지 마세요. 클렌징 도구의 모호한 날짜는 원본 날짜 규칙을 확인하기 전까지 REVIEW로 두고, 예산 시트는 선택 월·카테고리·거래 유형을 확인해 주세요. 같은 예제로 재현·수정 검증을 거친 뒤 안내하겠습니다.

## Out-of-scope request

EN: The download covers the documented template and its included guide. Your request for [specific addition] is outside that scope. I can describe a separate scope with inputs, deliverables, acceptance checks and a price proposal for your review. No extra work or charge will begin without agreement. I cannot accept account credentials or promise an untested integration.

KO: 다운로드 상품에는 설명된 템플릿과 안내서가 포함됩니다. 요청하신 [추가 사항]은 포함 범위 밖입니다. 입력·산출물·검증 기준·가격 제안을 별도 범위로 정리해 검토하실 수 있도록 하겠습니다. 합의 없이 추가 작업이나 청구를 시작하지 않습니다. 계정 자격 증명을 받거나 검증하지 않은 연동을 약속하지 않습니다.

## Shared FAQ

| Question | Data Cleaning Toolkit | Budget & Expense Tracker |
|---|---|---|
| What is included? | Workbook, optional Apps Script, Quick Start | Workbook, optional entry script, Quick Start |
| Input capacity? | Up to 1,000 formula-checked rows | 999 transactions, rows 7–1005 |
| Is the script required? | No; optional Google Sheets cleaned-copy workflow | No; optional Google Sheets entry menu |
| Does it fetch data? | No external validation or managed data cleanup | No bank connection or currency conversion |
| What does REVIEW mean? | A condition needs source review; not automatic proof of bad data | Invalid date/type/category/amount requires review |
| Which app is supported? | Confirm the release's tested app/version before promising compatibility | Confirm the release's tested app/version before promising compatibility |
| Can I request customization? | Separate agreed scope | Separate agreed scope |

## Operator routing

1. Classify the request using only approved facts; missing facts are UNKNOWN.
2. Use a sanitized synthetic reproduction. Never ask for raw buyer data or account access.
3. Check the product version and delivery manifest; preserve the original package.
4. Draft the response using the relevant template, replacing placeholders.
5. A human verifies facts, scope, timing and the current channel rules before sending.
6. Record a receipt only after actual delivery. Refund and cancellation requests go to human review under the applicable channel rules; this document does not set refund terms.

## Local rehearsal

Use fictional order `SYNTH-ORDER-001`. Select a verified buyer-only ZIP, check its manifest, extract to a temporary folder, compare each extracted hash to the source, and open the Quick Start. A successful local rehearsal proves packaging integrity only; it does not prove payment, marketplace delivery or buyer access.
