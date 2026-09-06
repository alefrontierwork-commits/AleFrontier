# 공개 클릭스트림 기반 사용자 탐색 행동 분석

> **신입 데이터 분석 포트폴리오 개인 프로젝트**입니다. 실제 의류 쇼핑몰의 공개 클릭스트림을 분석한 사례이며, 데이터에 구매·매출·사용자 식별 정보가 없으므로 전환율·매출·개별 고객 행동에 대한 결론은 주장하지 않습니다.

## 분석 질문

1. 한 세션에서 사용자는 얼마나 깊게 상품을 탐색하는가?
2. 상품 주 카테고리와 화면 내 사진 위치에 따라 탐색 깊이는 어떻게 다른가?
3. 탐색이 짧은 세션과 긴 세션의 비중은 어떻게 구성되는가?

## 데이터 출처

- UCI Machine Learning Repository, **Clickstream Data for Online Shopping**
- 2008년 4~8월 의류 쇼핑몰의 클릭스트림 165,474건
- 라이선스: CC BY 4.0
- 원문: https://archive.ics.uci.edu/dataset/553/clickstream%2Bdata%2Bfor%2Bonline%2Bshopping

원본에는 세션 ID, 세션 내 클릭 순서, 상품 카테고리, 상품 코드, 사진 위치, 가격, IP 국가 범주 등이 포함됩니다. 구매 완료 정보는 없습니다.

## 방법

- 세션 ID 단위로 클릭 수와 최대 클릭 순서를 계산해 탐색 깊이를 정의
- 주 카테고리·첫 클릭의 화면 위치별 세션 평균 탐색 깊이 비교
- `1회`, `2~3회`, `4~6회`, `7회 이상` 탐색 세그먼트로 분류
- 결과는 집계 수준으로만 제시하고 개인·구매·매출 성과로 확대 해석하지 않음

## 실행

UCI 원본 ZIP을 내려받아 압축을 풀고, 아래와 같이 실행합니다.

```bash
node src/analyze_clickstream.js --input "path/to/e-shop clothing 2008.csv"
```

실행 결과:

- `outputs/summary.json`: 재현 가능한 집계 결과
- `outputs/exploration_depth.svg`: 탐색 깊이 분포
- `outputs/category_comparison.svg`: 카테고리별 평균 탐색 깊이
- `outputs/portfolio-summary.md`: 포트폴리오용 해석과 한계

## SQL 관점

[sql/session_exploration.sql](sql/session_exploration.sql)는 같은 집계를 SQL로 작성한 예시입니다.

## 한계

- 2008년 단일 의류 쇼핑몰 데이터로, 현재 모바일 금융 서비스 사용자를 대표하지 않습니다.
- 클릭스트림에 구매 결과·로그인 상태·실험군·사용자 단위 장기 식별자가 없어 퍼널 전환, 리텐션, 인과 효과를 측정할 수 없습니다.
- 이 사례는 SQL·세션 집계·세그먼트 해석의 기초 역량을 보여 주며, 금융 서비스 성과를 주장하지 않습니다.
