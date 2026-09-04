# PostgreSQL 설치, 샘플 DB 적재, psql 접속 확인: 재현 가능한 로컬 DB 기반 만들기

## 1. 서론 / Introduction

PostgreSQL 설치 후에는 접속은 되는데 테이블이 안 보이거나, 팀원 PC에서만 적재가 실패하는 일이 자주 생겨요. 이 글은 PostgreSQL 설치, 샘플 DB 적재, `psql` 접속 확인을 하나의 **검증 가능한 데이터베이스 기반**으로 만드는 방법을 다룹니다.

파이썬은 PostgreSQL에 데이터를 적재하고 분석 결과를 읽는 대표적인 생태계예요. 그래서 Python 애플리케이션을 만들기 전에도 DB 연결과 권한을 먼저 재현 가능하게 만들어야 해요.

2026년 기준 PostgreSQL의 안정 릴리스는 18 계열이에요. 로컬 개발에서는 공식 바이너리 설치나 Docker를 선택할 수 있어요. 둘 다 어렵지 않지만, 팀 재현성과 운영 장애 재현까지 생각하면 선택 기준이 달라져요. [PostgreSQL 공식 다운로드 페이지](https://www.postgresql.org/download/)에서 운영체제별 패키지를 확인할 수 있어요.

> 이 글에서 배울 내용:  
> PostgreSQL 서버·DB·Role·`psql`의 관계, 최소 권한 샘플 주문 DB 만들기, 적재 결과 검증 SQL, 접속 실패 시 점검 체크리스트를 가져가실 수 있어요.

이번 글의 최종 산출물은 세 가지예요.

- 재실행 가능한 `init_sample_orders.sql`
- 제한된 읽기 전용 계정 `analyst_ro`
- Python에서도 그대로 쓸 수 있는 접속 검증 체크리스트

## 2. 본론1: 개념 설명 / Main Part 1: Concept explanation

### 서버와 데이터베이스를 분리해서 보는 법

이 구분이 필요한 이유는 “서버에는 접속됐는데 데이터가 없다”는 문제를 빠르게 분리하기 위해서예요. PostgreSQL 서버는 데이터베이스들을 실행하는 건물이라고 생각하면 쉬워요. 데이터베이스는 그 건물 안의 독립된 사무실이에요.

예를 들어 `postgres` 서버 안에 `sample_orders` 데이터베이스를 만들 수 있어요. `psql`이 실행된다고 해서 자동으로 원하는 DB에 들어간 것은 아니에요. 접속 직후 `\conninfo`로 현재 데이터베이스 이름을 확인해야 해요. 특히 `postgres` 기본 DB에 접속한 상태에서 업무용 DB가 비어 있다고 판단하면 안 돼요.

### Role은 “사람”보다 “권한 묶음”으로 이해하는 법

이 개념이 필요한 이유는 개발용 샘플 데이터라도 관리자 계정을 습관처럼 쓰면 권한 문제가 숨기기 때문이에요. Role은 PostgreSQL의 로그인 주체이자 권한 단위예요. 쉽게 말하면 건물 출입 카드예요.

`postgres`는 설치와 관리에 쓰는 강한 권한의 카드예요. 반면 분석용 계정은 `SELECT`만 허용하면 돼요. 읽기 전용 Role이 `DROP TABLE`을 실행하지 못하는 것은 불편함이 아니라 정상 동작이에요. 이 차이가 실제 운영 환경에서 실수로 데이터를 삭제하는 사고를 줄여줘요.

### `psql`은 접속 도구이자 검증 콘솔이에요

이 도구가 필요한 이유는 GUI 화면보다 현재 접속 정보와 오류를 더 정확히 남길 수 있기 때문이에요. `psql`은 PostgreSQL 공식 명령줄 클라이언트예요. 쉽게 말하면 DB에 직접 질문하고 답을 받는 터미널이에요.

`psql -U analyst_ro -d sample_orders`는 사용자와 DB를 명시하는 접속 방식이에요. 접속 뒤 `\dt`를 실행하면 현재 스키마에서 보이는 테이블을 확인할 수 있어요. `\conninfo`는 누구로, 어느 호스트와 포트에, 어느 DB로 접속했는지 알려줘요. 이 두 명령은 장애 티켓이나 포트폴리오 README에 그대로 남기기 좋아요.

### 샘플 데이터는 “작아도 현실적인 검증 데이터”여야 해요

이 개념이 필요한 이유는 적재 성공만 확인하는 데이터는 실제 쿼리 오류를 잡아주지 못하기 때문이에요. 샘플 DB는 공개 가능한 가상 데이터로 만든 작은 실험실이에요. 실명, 실제 이메일, 주문 번호 같은 개인정보는 넣지 않아야 해요.

이번 예제는 주문 상태와 금액, 주문일을 담은 네 행만 사용해요. 행 수는 작지만 집계, 날짜 필터, 취소 주문 제외라는 실무 조건을 검증할 수 있어요. 실제 고객 데이터를 복사하는 대신 구조와 분포만 흉내 내는 편이 안전해요. 데이터가 작아도 입력값과 기대값을 고정하면 팀 환경에서도 같은 결과가 나와요.

### 네이티브 설치와 Docker를 고르는 기준

이 판단이 필요한 이유는 설치 편의성과 환경 재현성이 항상 같은 방향으로 가지 않기 때문이에요. 개인 PC에서 빠르게 SQL을 연습한다면 네이티브 설치가 편해요. Windows에서는 공식 웹사이트 상단 메뉴 → [Download] → [Windows] → [Download the installer] 경로의 EDB 설치 관리자를 쓸 수 있어요. 공식 설치 관리자는 서버와 `psql`, pgAdmin을 함께 제공해요. [Windows 설치 관리자 안내](https://www.postgresql.org/download/windows/)도 확인해두세요.

팀원이 같은 버전과 설정을 반복해야 한다면 Docker가 더 유리해요. 이미지 태그와 포트, 초기화 파일을 코드로 고정할 수 있거든요. 대신 Docker 볼륨을 지우면 데이터도 사라질 수 있어요. 운영 데이터는 로컬 볼륨과 백업 정책 없이 컨테이너만 믿으면 안 돼요.

## 3. 본론2: 실제 연습 1개 / Main Part 2: exactly ONE practical exercise

### 실무 문제: 샘플 주문 DB에 안전하게 접속하고 적재 결과를 재현 가능하게 검증하는 방법

여기서 `psql` 접속은 성공했는데 테이블이 안 보이는 분들이 분명히 계실 거예요. 저도 처음에는 관리자 계정으로 적재한 뒤 다른 DB에 접속해서 한참 찾았거든요. 이번 실습은 그 오류를 일부러 막는 구조예요.

입력은 가상 주문 네 건이에요. 출력은 `orders` 테이블, 정확히 4개의 행, 그리고 완료 주문 매출 `64,000`이에요. 관리자 Role은 생성과 적재만 맡아요. 읽기 전용 Role은 조회와 검증만 맡아요.

### 설치와 초기화 SQL을 준비하는 법

네이티브 설치를 선택했다면 아래 화면 경로에서 설치를 시작해요.

① 웹 브라우저 상단 주소창에 PostgreSQL 공식 다운로드 페이지 입력 → ② 화면 가운데 운영체제 목록에서 [Windows], [macOS], 또는 [Linux] 선택 → ③ Windows라면 화면 가운데 [Download the installer] 클릭 → ④ 설치 관리자 화면 가운데 [Next] 클릭 → ⑤ [PostgreSQL Server]와 [Command Line Tools] 체크 확인 → ⑥ 포트 입력 화면에서 `5432` 확인 → ⑦ 비밀번호 입력 후 [Next] 클릭해요.

설치 뒤에는 터미널을 열어요. Windows라면 화면 왼쪽 아래 [시작] 버튼 → [Windows Terminal] 검색 → [Windows Terminal] 클릭 순서예요. macOS와 Linux는 화면 하단 또는 앱 목록의 [Terminal] 앱을 열면 돼요.

프로젝트 폴더에 아래 파일을 `init_sample_orders.sql` 이름으로 저장해요.

```sql
-- 관리자 Role로 sample_orders DB에 접속한 상태에서 실행합니다.

DROP TABLE IF EXISTS public.orders;

CREATE TABLE public.orders (
    order_id     integer PRIMARY KEY,
    customer_key text NOT NULL,
    ordered_at   date NOT NULL,
    status       text NOT NULL CHECK (status IN ('paid', 'cancelled')),
    amount_krw   integer NOT NULL CHECK (amount_krw >= 0)
);

INSERT INTO public.orders
    (order_id, customer_key, ordered_at, status, amount_krw)
VALUES
    (1001, 'demo-a12', DATE '2026-09-01', 'paid',      12000),
    (1002, 'demo-b34', DATE '2026-09-01', 'paid',      22000),
    (1003, 'demo-c56', DATE '2026-09-02', 'cancelled', 18000),
    (1004, 'demo-d78', DATE '2026-09-02', 'paid',      30000);

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'analyst_ro') THEN
        CREATE ROLE analyst_ro LOGIN PASSWORD 'change-this-local-password';
    END IF;
END
$$;

REVOKE ALL ON DATABASE sample_orders FROM PUBLIC;
GRANT CONNECT ON DATABASE sample_orders TO analyst_ro;
GRANT USAGE ON SCHEMA public TO analyst_ro;
GRANT SELECT ON TABLE public.orders TO analyst_ro;
```

비밀번호 `change-this-local-password`는 예제용이에요. 실제 작업에서는 Git에 올리지 않는 환경 변수나 비밀 관리 도구로 바꾸세요. 특히 포트폴리오 저장소에 실사용 비밀번호를 넣으면 안 돼요.

### 생성부터 접속 검증까지 하는 법

① [Windows Terminal] 화면 상단 탭 오른쪽의 더하기 버튼(+) 클릭 → ② 열린 터미널에 아래 명령 입력 → ③ Enter 키를 눌러 관리자 DB에 접속해요.

```bash
psql -U postgres -d postgres
```

① `postgres=#` 프롬프트에 아래 SQL 입력 → ② Enter 키 입력 → ③ `CREATE DATABASE` 출력 확인해요.

```sql
CREATE DATABASE sample_orders;
```

① 터미널에서 `\q` 입력 → ② Enter 키 입력 → ③ 아래 명령으로 새 DB에 SQL 파일을 적재해요.

```bash
psql -U postgres -d sample_orders -f init_sample_orders.sql
```

① 터미널에 아래 명령 입력 → ② `analyst_ro` 비밀번호 입력 → ③ `sample_orders=>` 프롬프트가 보이는지 확인해요.

```bash
psql -U analyst_ro -d sample_orders
```

① `sample_orders=>` 프롬프트에 `\conninfo` 입력 → ② Enter 키 입력 → ③ 사용자와 데이터베이스 이름을 확인해요.  
① 같은 화면에 `\dt` 입력 → ② Enter 키 입력 → ③ `public | orders | table` 행이 보이는지 확인해요.  
① 같은 화면에 아래 검증 SQL 입력 → ② Enter 키 입력 → ③ 행 수와 매출 합계를 기대값과 비교해요.

```sql
SELECT
    COUNT(*) AS total_rows,
    COUNT(*) FILTER (WHERE status = 'paid') AS paid_rows,
    SUM(amount_krw) FILTER (WHERE status = 'paid') AS paid_revenue_krw
FROM public.orders;
```

기대 출력은 아래와 같아요.

```text
 total_rows | paid_rows | paid_revenue_krw
------------+-----------+------------------
          4 |         3 |            64000
```

### 결과 검증 기준과 재사용 체크리스트

이 실습의 핵심은 “오류가 없었다”가 아니라 결과를 수치로 확인하는 거예요.

- `\conninfo`에 `analyst_ro`, `sample_orders`, 예상 포트가 모두 표시돼야 해요.
- `\dt`에 `orders` 테이블이 보여야 해요.
- 전체 행 수는 `4`여야 해요.
- 결제 완료 행 수는 `3`이어야 해요.
- 결제 완료 매출 합계는 `64000`이어야 해요.
- 아래 명령은 실패해야 해요. 읽기 전용 권한이 실제로 작동한다는 증거거든요.

```sql
DELETE FROM public.orders WHERE order_id = 1001;
```

`ERROR: permission denied for table orders`가 나오면 정상이에요. 반대로 삭제가 성공했다면 `analyst_ro`에 과도한 권한이 부여된 상태예요.

### 실패했을 때 수정하는 법

인증 실패가 나오면 입력한 사용자와 비밀번호를 먼저 확인해요. `password authentication failed for user "analyst_ro"`는 대개 Role 생성 시 입력한 비밀번호와 접속 시 입력한 값이 다를 때 발생해요. 관리자 접속 후 아래 SQL로 로컬 개발용 비밀번호를 다시 설정할 수 있어요.

```sql
ALTER ROLE analyst_ro WITH PASSWORD 'new-local-password';
```

`connection refused` 또는 포트 충돌이 나오면 5432 포트를 다른 PostgreSQL 또는 프로그램이 이미 쓰는 상태일 수 있어요. Windows에서는 화면 왼쪽 아래 [시작] 버튼 → [서비스] 검색 → [서비스] 클릭 → 목록에서 [postgresql-x64-18] 상태 확인 순서로 서버가 실행 중인지 봐야 해요. 다른 서버가 5432를 쓰고 있다면 설치 시 정한 포트를 명시해 접속해요.

```bash
psql -h localhost -p 5433 -U analyst_ro -d sample_orders
```

한글 CSV를 `COPY`로 적재할 때 글자가 깨지면 데이터베이스 인코딩과 파일 인코딩을 확인해야 해요. UTF-8 CSV라면 `COPY ... WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')`를 명시해요. `permission denied`가 발생하면 `GRANT SELECT ON TABLE public.orders TO analyst_ro;`가 실행됐는지 확인하세요.

## 4. FAQ: exactly 3 questions and answers

### Q1. PostgreSQL 설치 후 `psql` 명령어를 찾을 수 없거나 실행되지 않으면 어떻게 해결하나요?

Windows 설치 관리자에서 [Command Line Tools]가 빠졌을 수 있어요.  
화면 왼쪽 아래 [시작] 버튼 → [Windows Terminal] 클릭 후 설치 경로를 먼저 확인해보세요.  
일반적으로 `C:\Program Files\PostgreSQL\18\bin\psql.exe`에 있어요.  
해당 파일이 있다면 전체 경로로 실행해 원인을 분리할 수 있어요.  
실행이 된다면 시스템 환경 변수 `Path`에 그 `bin` 폴더를 추가하면 돼요.  
화면 왼쪽 아래 [시작] 버튼 → [환경 변수] 검색 → [시스템 환경 변수 편집] → [환경 변수] → 사용자 [Path] → [새로 만들기] 순서예요.  
터미널을 완전히 다시 열고 `psql --version`으로 확인하세요.

### Q2. 샘플 DB 적재 중 권한 거부 또는 `role does not exist` 오류가 발생하면 무엇을 확인해야 하나요?

`role does not exist`는 접속하려는 사용자 이름과 실제 Role 이름이 다른 경우가 많아요.  
관리자 계정으로 접속한 뒤 `\du`를 입력하면 Role 목록을 확인할 수 있어요.  
`analyst_ro`가 없다면 `CREATE ROLE analyst_ro LOGIN PASSWORD '로컬비밀번호';`를 실행하세요.  
`permission denied`는 Role이 존재하지만 DB, 스키마, 테이블 권한 중 하나가 빠진 상태예요.  
`GRANT CONNECT ON DATABASE sample_orders TO analyst_ro;`부터 실행해야 해요.  
이어서 `GRANT USAGE ON SCHEMA public TO analyst_ro;`와 테이블 `SELECT` 권한을 부여하세요.  
권한은 사무실 열쇠처럼 단계별이에요. 건물 출입 권한만 있어도 서랍을 열 수는 없어요.

### Q3. `psql` 접속은 성공했는데 테이블이나 데이터가 보이지 않을 때 어떻게 점검하나요?

가장 먼저 `\conninfo`로 현재 데이터베이스가 `sample_orders`인지 확인하세요.  
기본 DB인 `postgres`에 접속한 상태라면 적재한 테이블이 보이지 않는 것이 정상이에요.  
터미널에서 `\c sample_orders analyst_ro`를 입력하면 DB와 사용자 전환을 시도할 수 있어요.  
그다음 `\dt public.*`로 `public` 스키마 안의 테이블을 명시해서 조회하세요.  
테이블은 보이는데 행 수가 0이면 `psql -f init_sample_orders.sql` 실행 결과를 다시 확인해야 해요.  
오류 메시지가 있었다면 일부 SQL만 실행됐을 가능성이 있어요.  
`SELECT COUNT(*) FROM public.orders;` 결과가 `4`인지 확인하면 적재 완료를 숫자로 판단할 수 있어요.

## 5. 결론 / Conclusion

PostgreSQL 설치의 완료 기준은 서버가 켜졌다는 표시가 아니에요. 누가 어떤 Role로 어느 DB에 접속했고, 기대한 데이터와 권한이 실제로 보이는지가 기준이에요.

이번 구성에서 가져갈 핵심은 세 가지예요.

- 관리자 적재 계정과 읽기 전용 분석 계정을 분리해요.
- 초기화 SQL로 테이블과 샘플 데이터를 재현해요.
- `\conninfo`, `\dt`, 행 수, 집계값, 권한 거부까지 함께 검증해요.

이 구조는 이후 Python의 `psycopg`나 SQLAlchemy 연결 문자열에도 그대로 이어져요. 환경 변수, `init_sample_orders.sql`, 검증 쿼리를 같은 저장소에서 관리하면 팀원과 면접관 모두 결과를 재현할 수 있어요.

이 글이 도움이 됐다면 북마크해두세요! 다음 글에서는 Python에서 환경 변수로 PostgreSQL에 안전하게 연결하고, 이 검증 쿼리를 자동 테스트로 만드는 방법을 다룰 예정이에요. 막히는 부분이 있으면 댓글로 남겨주시면 같이 해결해봐요!