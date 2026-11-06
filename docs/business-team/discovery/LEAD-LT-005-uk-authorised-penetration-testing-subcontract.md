# LEAD-LT-005 — 영국 기업 대상 허가 기반 침투테스트 하청

- 상태: 보류 — 수요·법률 경계·공개 공급자 가격은 확인했으나, 사용자 역량·하청 보수·반복 청구일·세후 수익 경로가 검증되지 않아 60개 적격 수에 미포함
- 분류: 장기 후보
- 초기 진출 지역: 영국 민간 기업의 명시적 서면 허가를 받은 웹 애플리케이션·API 테스트. 공공부문 및 CNI 직접 수주는 현재 범위에서 제외한다.
- 조사 접근일: 2026-10-20

## 고객 문제와 제안

영국 중소기업과 디지털 에이전시가 출시 전 또는 정기적으로 웹 애플리케이션/API의 보안 약점을 찾고, 우선순위가 있는 재현 가능한 보고서와 수정 후 재시험을 구매할 수 있다. 장기 진입 경로는 기존 보안업체에 보조 테스터·보고서 작성·재시험을 공급하는 계약이다. 고객이 정한 범위와 테스트 창 안에서만 작업하며, 허가 없는 표적 탐색이나 취약점 악용은 서비스에 포함하지 않는다.

## 확인된 수요와 가격 신호

- 영국 National Energy System Operator의 2026년 조달 공고는 인프라·웹 앱/API 테스트와 모의 공격을 포함하는 침투테스트 패널을 공고했다. 이는 특정 공공 발주의 존재를 증명하지만 신규 개인의 진입권이나 반복 매출을 증명하지 않는다. 공공 발주에는 CHECK 자격과 보안심사가 적용될 수 있어 이 후보의 초기 고객군으로 삼지 않는다.
- London Borough of Enfield도 2026년 “Service Days & Penetration Testing Service” 계약 공고를 게시했다. 공공 부문에서 반복 구매 항목이 존재한다는 신호이며, 해당 가격을 하청자가 받는다고 해석하지 않는다.
- UK Digital Marketplace의 한 CREST Penetration Testing 공급자 요율표는 £500/일을 표시한다. 이는 공급자 대고객 등록 요율이지 하청 테스터의 임금 또는 실제 체결 단가가 아니다. 실제 하청 정산액과 지속 청구량은 UNKNOWN이다.
- NCSC 안내에 따르면 민간 조직의 침투테스트가 반드시 CHECK 공급자를 거쳐야 하는 것은 아니다. 반면 공공부문·CNI용 CHECK 공급자는 Cyber Essentials Plus, 회사 명의의 선행 보고서 2건, 팀원 SC 보안인가 자격 및 UK Cyber Security Council Security Testing Principal 이상 팀장 등 기준을 충족해야 한다. 사용자의 현재 자격·경력은 UNKNOWN이므로 공공 조달 적격 후보로 세지 않는다.

## 합법·안전 경계 (영국 초기 진입 범위)

Computer Misuse Act 1990 제1조는 알고 있는 무단 접근을 범죄로 규정한다. 따라서 모든 테스트는 시스템 권한자가 승인한 서면 계약과 사전 정의된 scope에 한정한다. 계약에는 도메인/IP·계정·허용 기법·기간·시험 데이터·제3자/클라우드 제외 범위·서비스 중단 한도·긴급 중지 담당자·증거 저장과 삭제 시점·보고서 배포 대상을 적는다. 소유권이 불분명하거나 승인 범위를 벗어난 자산은 검사하지 않고 즉시 중지한다. 공개 버그바운티는 각 프로그램의 명시 규칙 범위에서만 별도 수행한다. 이 문서는 법률 자문이 아니며, 실제 계약과 영국·한국의 관할 및 보험 요건은 전문가 확인이 필요하다.

## 진입 요건과 일정 가정

안전한 실습 랩에서 웹/API 위협 모델링, 인증·세션·권한 통제, OWASP 테스트 방법, 증거 최소화, 영향도 평가, 재현 가능한 보고서 작성, 수정 확인을 숙달해야 한다. 실서비스 작업은 경험 많은 업체의 감독·계약 아래부터 시작한다. 실습·포트폴리오·보험과 공급업체 심사를 거쳐 첫 유급 하청에 이르기까지 12–24개월은 계획 가정일 뿐이며, 사용자의 현재 사이버보안 역량과 영어·영업 준비도를 확인하지 않았다. 초기비용과 주당 학습시간도 교육 선택·보험 인수 조건을 조사하기 전에는 UNKNOWN이다.

## 세후 목표 선별 산식 — 사업성 미확인

비교 가능한 공개 고객 청구 요율은 £500/일이다. 아래는 하청 할인·반복 수요·비용·세금 적립을 임시 가정으로 둔 민감도 계산이며, 하청 시장의 실제 보수나 수주 가능성 증거가 아니다. 환율은 비교용으로 £1=₩1,700, 월 비용은 교육·보험·회계·도구·송금비 합계 ₩1.2m, 세금·의무 사회보험 적립은 영업이익의 50%로 가정한다.

| 시나리오 | 하청 청구일·단가 가정 | 매출 | 비용 후 이익 | 50% 적립 후 가용액 |
|---|---:|---:|---:|---:|
| 낮음 | 6일 × £300 | ₩3.06m | ₩1.86m | ₩0.93m |
| 기준 | 11일 × £400 | ₩7.48m | ₩6.28m | ₩3.14m |
| 높음 | 14일 × £400 | ₩9.52m | ₩8.32m | ₩4.16m |

월 11일 청구, 실제 £400 하청 단가, 50% 적립 후에도 월 ₩3m을 유지해야만 산식상 목표를 넘는다. £400은 £500 공개 고객 요율보다 20% 낮춘 임의 할인치다. 하청 보수·고정 청구일·보험료가 확인되지 않아 기준 시나리오를 사업성 증거로 인정하지 않고 보류한다. 세후 실수령액은 한국 사업소득, 종합소득세·지방소득세, 국민연금·건강보험 자격과 다른 소득에 따라 달라진다. 적립률은 세무 계산 결과가 아니며 실제 진입 전 국내 세무사에게 확인한다.

## 주요 위험과 저비용 검증

- 핵심 위험: 실무 능력·평판·보험 부족, 하청 단가가 너무 낮거나 일이 불규칙함, 오탐·서비스 중단·데이터 노출에 따른 책임, scope 오해로 인한 무단 접근, 공공부문 자격 장벽, 환율·세금·사회보험 비용.
- 검증 순서: (1) 격리된 허가형 랩에서 테스트와 보고서 샘플을 만들고 독립 검토를 받는다. (2) 보험사와 보안업체의 요구 자격·보험 한도를 조사한다. (3) 영국 민간 보안업체의 공개 공급자 요건과 실제 하청 일당·월 배정일을 자료로 확인한다. (4) 서면 계약이 있는 감독형 파일럿으로 시간·비용·수정 책임을 기록한다. 외부 업체에 연락하거나 실제 시스템을 시험하는 행위는 별도 인간 승인과 서면 scope가 확보되기 전에는 하지 않는다.
- 승격 기준: 증빙 가능한 실무 역량과 보험 가능성, 서면으로 확인한 하청 단가·월 11일 수준의 지속 작업량, 계약/법률 경계, 개인 상황을 반영한 세후 산식이 모두 갖춰질 때만 적격 후보로 재평가한다.

## 출처 (접근 2026-10-20)

1. NCSC, CHECK provider requirements — CHECK가 공공부문·CNI의 허가된 테스트를 위한 제도이며 공급자 요건 설명: https://www.ncsc.gov.uk/schemes/check/information-for-providers
2. NCSC, CHECK information for buyers — 민간 조직은 CHECK provider가 필수는 아니며 공공부문·CNI의 보증 범위 설명: https://www.ncsc.gov.uk/schemes/check/information-for-buyers
3. UK legislation, Computer Misuse Act 1990, section 1 — 무단 접근 범죄: https://www.legislation.gov.uk/ukpga/1990/18/section/1
4. NCSC, Penetration testing guidance — 사전 합의된 범위·시험·보고 절차에 관한 구매자/수행자 안내: https://www.ncsc.gov.uk/guidance/penetration-testing
5. UK Find a Tender, NESO penetration testing panel, notice 2025/S 000-000974 — £750,000 estimated value excluding VAT; requires CHECK-accredited testers and clearance where necessary: https://www.find-tender.service.gov.uk/Notice/000974-2025
6. UK Find a Tender, London Borough of Enfield, Service Days & Penetration Testing Service, published 2026-03-09: https://www.find-tender.service.gov.uk/Notice/021097-2026
7. UK Digital Marketplace, CREST Penetration Testing, supplier listing at £500 per unit day: https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/214169772377737

