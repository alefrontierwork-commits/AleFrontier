# 블로그 채널 운영 원칙

작성일: 2026-09-16  
근거 수준: **사용자 운영 결정**. 아래 역할은 플랫폼의 검색 노출 규칙이나 성과 예측이 아니다.

## 채널별 역할

| 채널 | 콘텐츠 범위 | 운영 기준 |
| --- | --- | --- |
| 네이버 | 공통 주제 | 기존 운영 방식을 그대로 유지한다. 한국어 우선, 짧은 모바일 문단, 실습 1개, Q&A 3개, Q&A 제외 1,500자 이상은 내부 운영 규칙이다. |
| 티스토리 | AI | AI 초기 개념부터 오케스트레이션 이후의 실제 작업까지, 학습·구현·검증 흐름을 한국어로 다룬다. 주 1프로젝트+GitHub 원칙 적용(아래 참고). |
| 블로그스팟 한글 | Unity·Unreal Engine | 작은 기능부터 고급 기능까지 직접 구현한 과정을 한국어로 기록한다. 모든 글은 실제 구현·검증 범위를 분명히 한다. 주 1프로젝트+GitHub 원칙 적용(아래 참고). |
| 블로그스팟 영문 | Data engineering | 데이터 엔지니어링 프로젝트와 기술 기록을 영어로 발행한다. 세부 로드맵은 Notion에 추가 중이며, 완료 전까지 이 문서와 `docs/annual-content-roadmap.md`를 로컬 기준으로 사용한다. 주 1프로젝트+GitHub 원칙을 이미 적용 중(v2, 52주 체제). |
| WordPress | 판매 예정 모델·상품 | 판매할 모델 또는 상품의 기본 개념, 필요한 이유, 적용 맥락을 정리한 설명형 글을 발행한다. 제품 성능·효과는 검증 가능한 근거가 있을 때만 단정한다. |

## 주 1프로젝트 + GitHub 원칙 (2026-09-16 확정)

AI·Unity·Unreal·데이터 엔지니어링 4개 콘텐츠 트랙은 매일 발행 빈도를 유지하되, 한 주
(7일)의 매일 글이 하나의 작은 프로젝트로 수렴하고 그 결과물을 주 1회 GitHub에 커밋하는
구조를 따른다. 표준 7일 배분(데이터 엔지니어링 트랙 v2에서 이미 쓰던 템플릿)은 다음과
같다: Day1 개념+이번 주 프로젝트 소개 → Day2-3 구현 → Day4 테스트/검증 → Day5 문서화 →
Day6 마무리+GitHub 커밋 → Day7 그 주 프로젝트 정리·회고. Unity·Unreal은 원래 실습 코드
기반이라 이 구조에 바로 맞고, AI 트랙 Phase 1(1~4주, 개념 설명 위주)은 순수 개념 글로는
GitHub 산출물이 없어 **작은 도구 스크립트를 만드는 실습형으로 재설계**했다
(`docs/content-calendar-tistory-ai.md` 참고: W1 토큰/컨텍스트 윈도우 계산기, W2 프롬프트
템플릿 A/B 비교 도구, W3 AI 답변 신뢰성 체크 도구, W4 PII·프롬프트 인젝션 스캐너).

### 트랙별 GitHub 저장소 (2026-09-16 확정, 문서에서는 플랫폼명 대신 콘텐츠 트랙명 사용)

| 콘텐츠 트랙 | 저장소 | 계정 | 공개 범위 |
| --- | --- | --- | --- |
| AI | [`ai-weekly-projects`](https://github.com/RaphaelAhn/ai-weekly-projects) | RaphaelAhn | Public — 생성 완료 (2026-09-16) |
| Unity | [`unity-weekly-projects`](https://github.com/RaphaelAhn/unity-weekly-projects) | RaphaelAhn | Public — 생성 완료 (2026-09-16) |
| Unreal | [`unreal-weekly-projects`](https://github.com/RaphaelAhn/unreal-weekly-projects) | RaphaelAhn | Public — 생성 완료 (2026-09-16) |
| 데이터 엔지니어링 | [`data-engineering-weekly-projects`](https://github.com/RaphaelAhn/data-engineering-weekly-projects) | RaphaelAhn | Public — 생성 완료 (2026-09-16) |

4개 트랙 저장소 전부 **RaphaelAhn**(개인 개발자 포트폴리오용) 계정으로 통일했다
(2026-09-16, 사용자 결정 — 처음 3개는 alefrontierwork-commits로 만들었다가 삭제 후
재생성).

저장소 이름·문서 어디에도 "티스토리"·"블로그스팟" 등 플랫폼명을 쓰지 않는다(사용자
결정). 위 채널별 역할 표는 어느 플랫폼에 "글"을 발행하는지를 나타낼 뿐이며, GitHub
저장소 이름·구조는 완전히 별개로 콘텐츠 트랙 기준을 따른다.

## 공통 경계

- 기존에 발행된 글의 URL·본문·게시 상태는 이 결정만으로 변경하지 않는다.
- 실제 발행, Notion 로드맵 추가, GitHub 공개 커밋은 각각 사람 승인 후에만 한다.
- 관측 데이터와 운영 가설은 플랫폼의 공식 정책이나 검색 순위 규칙으로 표현하지 않는다.
