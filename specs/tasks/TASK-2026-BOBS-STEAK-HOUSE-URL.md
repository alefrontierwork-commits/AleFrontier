# TASK-2026-BOBS-STEAK-HOUSE-URL: 공개 게임 주소 기록

## Goal

사용자가 제공한 Bob's Steak House 공개 URL을 저장소에 기록하고 커밋·푸시한다.

## Scope

- In scope: 공개 주소 문서와 작업 기록 추가, 해당 변경 커밋·푸시.
- Out of scope: 게임 소스 수집, 배포 변경, 기존 작업 변경.

## Inputs and evidence

- 사용자 제공 URL: https://bobs-steak-house-seoul.aseongchan23.chatgpt.site
- 웹 도구는 URL 열기를 거부했다. 배포·공개 상태는 사용자 제공 정보로만 기록한다.

## Acceptance criteria

- [x] 공개 주소와 정보 출처를 문서에 기록한다.
- [x] `scripts/harness_check.ps1` passes.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: YES. 사용자가 이번 변경의 커밋·푸시를 명시적으로 요청했다.
- Sensitive-data handling: 공개 URL만 기록한다.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Files changed: `docs/bobs-steak-house.md`, 이 작업 기록.
- Verification command and result: `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` 통과(10 artifacts); 이후 `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` 통과(177 passed, 1 skipped; 54.24s). 기존 작업 트리의 검증 스크립트로 실행했다.
- Evidence produced: 공개 URL 및 출처 문서.
- Remaining risks: 실제 게임 접속·동작 미검증. 원격 최신 상태 조회(`git fetch origin`)는 GitHub의 `Repository not found` 응답으로 실패해 푸시 접근이 확인되지 않았다. 테스트 1건은 suite에서 skipped로 보고했다.
- Confidence: HIGH (사용자 제공 URL의 기록 범위).
