# [Day 1] PostgreSQL 설치 후 샘플 DB 적재와 psql 접속 확인까지

## 1. 서론 / Introduction

PostgreSQL 설치는 끝났는데, Python 코드에서 연결 오류가 나거나 권한 때문에 쿼리가 막힌 적 있으세요? `psql` 접속 확인까지 마쳐야 설치가 성공한 것이고, 샘플 DB 검증은 그다음 개발 시간을 아껴줘요.

파이썬은 데이터 처리와 자동화를 맡고, PostgreSQL은 그 결과를 안정적으로 저장하고 조회하는 데이터베이스예요. 그래서 이 둘은 분석용 백엔드나 포트폴리오 프로젝트에서 자주 함께 쓰이거든요.

2026년 기준 PostgreSQL 18 계열을 기준으로 설명할게요. 공식 지원 버전과 최신 마이너 버전은 [PostgreSQL 공식 다운로드 페이지](https://www.postgresql.org/download/)에서 확인할 수 있어요.

이 글의 최종 산출물은 두 가지예요.

> **이 글에서 배울 내용:**  
> - 관리자 계정과 애플리케이션 계정을 분리하는 기준  
> - 샘플 주문 DB를 적재하는 SQL 덤프  
> - `psql` 접속, 행 수, 조인, 읽기 권한을 확인하는 검증 체크리스트  

겁먹을 필요 없어요. 설치 화면을 통과하는 것이 목적이 아니라, Python 애플리케이션이 접속해도 문제가 없는 로컬 개발 환경을 만드는 것이 목적이에요.

---

## 2. 본론1: 개념 설명 / Main Part 1: Concept explanation

### PostgreSQL 서버와 데이터베이스를 구분하는 방법

이 구분이 필요한 이유는 “접속은 됐는데 원하는 DB가 없다”는 문제를 빠르게 진단하기 위해서예요. PostgreSQL 서버는 여러 데이터베이스를 담는 하나의 건물이라고 생각하면 쉬워요.

`lab_orders` 같은 데이터베이스는 건물 안의 개별 사무실이에요. 서버가 실행 중이어도 해당 데이터베이스가 없으면 접속은 실패해요.

기본 포트는 `5432`예요. 다만 다른 PostgreSQL 인스턴스나 Docker 컨테이너가 이미 사용 중이면 포트를 바꿔야 해요.

Windows에서는 설치 마법사에서 포트를 선택해요. 설치 화면 가운데 → [Port] 입력칸 → `5432` 확인 → [Next] 버튼을 누르면 돼요.

### Role은 사용자와 권한 묶음을 함께 다루는 단위예요

이 구분이 필요한 이유는 Python 앱에 관리자 권한을 주지 않기 위해서예요. Role은 쉽게 말해 DB에 들어오는 사람의 신분증과 출입 권한을 합친 개념이에요.

`postgres`는 설치 시 만든 강력한 관리자 Role이에요. 테이블 삭제와 Role 생성까지 할 수 있으므로, 애플리케이션 접속용으로 계속 쓰면 사고 범위가 커져요.

반면 `app_reader`는 샘플 데이터를 읽기만 하는 Role이에요. 비유하면 건물 관리자가 아니라 열람실 이용자예요.

PostgreSQL에서는 Role에 `LOGIN` 속성을 줘야 실제 접속 계정으로 사용할 수 있어요. 슈퍼유저 권한은 꼭 필요한 관리 작업에만 써야 한다는 점도 공식 문서에서 강조해요. [CREATE ROLE 공식 문서](https://www.postgresql.org/docs/current/sql-createrole.html)

### `psql`은 가장 빠른 연결 진단 도구예요

이 도구가 필요한 이유는 Python, ORM, GUI 도구를 모두 빼고 DB 자체의 상태를 확인할 수 있기 때문이에요. `psql`은 PostgreSQL에 명령을 보내고 결과를 받는 공식 터미널 클라이언트예요.

GUI에서 접속이 안 될 때도 `psql`이 되면 서버, 포트, 계정의 기본 상태는 정상일 가능성이 커요. 반대로 `psql`도 안 되면 애플리케이션 코드보다 서버 상태부터 봐야 해요.

`\conninfo`는 현재 접속 정보 확인이에요. `\dt`는 현재 DB에서 볼 수 있는 테이블 목록을 보여줘요.

Windows에서는 화면 왼쪽 아래 → [시작] 버튼 → `PowerShell` 검색 → [Windows PowerShell] 클릭으로 실행할 수 있어요. 이후 `psql` 명령을 입력하면 돼요.

### 인코딩과 포트는 초기에 고정하는 편이 좋아요

이 기준이 필요한 이유는 한글 데이터와 Python 문자열이 섞일 때 원인 불명의 깨짐을 막기 위해서예요. 개발용 DB도 `UTF8`로 생성하면 CSV, API 응답, 한글 상품명 처리에서 예측 가능성이 높아져요.

`template0`은 새 DB를 만들 때 불필요한 템플릿 설정 영향을 줄이는 기반 템플릿이에요. 쉽게 말하면 깨끗한 원본 서식이에요.

포트는 팀 프로젝트의 README와 `.env.example`에 명시해두세요. 로컬은 `5432`, Docker는 `5433`처럼 충돌을 피하는 규칙이 있으면 디버깅 비용이 줄어요.

성능 테스트 전에는 행 수와 조인 결과가 맞는지 먼저 보세요. 잘못 적재된 10만 행은 빠르게 조회돼도 올바른 데이터가 아니거든요.

---

## 3. 본론2: 실제 연습 1개 / Main Part 2: exactly ONE practical exercise

### 실무 문제: 분석용 주문 DB를 적재하고 앱 접속 전 품질·권한 검증하기

여기서 빨간 오류가 뜨는 분들이 분명히 계실 거예요. 특히 `postgres`로는 접속되는데 Python용 계정으로는 테이블이 안 보이는 상황이 자주 생기거든요.

원인은 보통 세 가지예요. DB는 만들었지만 덤프를 다른 DB에 복원했거나, 테이블 권한을 주지 않았거나, 기존 서버가 포트를 점유한 경우예요.

이번 실습의 입력은 `sample_orders.sql` 파일이에요. 기대 출력은 고객 3명, 주문 4건, 주문 항목 4건이며, 읽기 전용 계정이 조인 쿼리를 실행하는 상태예요.

### 샘플 주문 DB를 만드는 방법

① 화면 왼쪽 아래 → [시작] 버튼 → `PowerShell` 검색 → [Windows PowerShell] 클릭 → 아래 명령으로 관리자 DB에 접속해요.

```powershell
psql -h 127.0.0.1 -p 5432 -U postgres -d postgres -W
```

② `postgres=#` 프롬프트에서 아래 명령을 실행해 UTF-8 데이터베이스를 만들어요.

```sql
CREATE DATABASE lab_orders
  WITH ENCODING 'UTF8'
  TEMPLATE template0;
```

③ 화면 왼쪽 위 → PowerShell 탭의 [새 탭] 버튼(플러스 `+` 모양) 클릭 → 작업 폴더로 이동한 뒤 `sample_orders.sql` 파일을 만들어요. 파일 내용은 아래 SQL 덤프예요.

```sql
CREATE TABLE customers (
  customer_id INTEGER PRIMARY KEY,
  customer_name TEXT NOT NULL,
  region TEXT NOT NULL
);

CREATE TABLE orders (
  order_id INTEGER PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
  ordered_at DATE NOT NULL,
  total_amount NUMERIC(12, 0) NOT NULL CHECK (total_amount > 0)
);

CREATE TABLE order_items (
  order_item_id INTEGER PRIMARY KEY,
  order_id INTEGER NOT NULL REFERENCES orders(order_id),
  product_name TEXT NOT NULL,
  quantity INTEGER NOT NULL CHECK (quantity > 0)
);

INSERT INTO customers VALUES
  (1, '김민서', '서울'),
  (2, '이준호', '부산'),
  (3, '박서연', '대전');

INSERT INTO orders VALUES
  (101, 1, '2026-09-01', 120000),
  (102, 2, '2026-09-02', 80000),
  (103, 1, '2026-09-03', 50000),
  (104, 3, '2026-09-04', 150000);

INSERT INTO order_items VALUES
  (1, 101, 'Python 데이터 분석 강의', 1),
  (2, 102, 'PostgreSQL 실습 키트', 2),
  (3, 103, 'SQL 쿼리 템플릿', 3),
  (4, 104, '데이터 파이프라인 가이드', 2);
```

④ PowerShell 화면에 돌아와 아래 명령을 실행해 덤프를 적재해요. 일반 텍스트 SQL 덤프는 `psql -f`로 복원하는 것이 가장 단순해요.

```powershell
psql -h 127.0.0.1 -p 5432 -U postgres -d lab_orders -W -f .\sample_orders.sql
```

⑤ 다시 관리자 계정으로 접속한 뒤, 읽기 전용 Role과 권한을 만들어요. 비밀번호는 SQL 명령에 적지 않고 `\password`로 입력하는 편이 안전해요.

```sql
CREATE ROLE app_reader LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
\password app_reader

REVOKE ALL ON DATABASE lab_orders FROM PUBLIC;
GRANT CONNECT ON DATABASE lab_orders TO app_reader;
GRANT USAGE ON SCHEMA public TO app_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO app_reader;
```

⑥ 관리자 세션에서 `\q`로 나와요. 이어서 읽기 전용 계정으로 접속한 뒤, 아래 검증 SQL을 실행해요.

```powershell
psql -h 127.0.0.1 -p 5432 -U app_reader -d lab_orders -W
```

```sql
\conninfo
\dt public.*

SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
ORDER BY table_name;

SELECT
  c.customer_name,
  COUNT(o.order_id) AS order_count,
  SUM(o.total_amount) AS total_amount
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
GROUP BY c.customer_name
ORDER BY total_amount DESC;

SELECT current_user, current_database(), current_setting('server_encoding');
```

### 결과 예시와 검증 기준

행 수 검증의 기대값은 아래와 같아요.

| table_name | row_count |
|---|---:|
| customers | 3 |
| order_items | 4 |
| orders | 4 |

조인 결과에서는 `김민서`의 주문 건수가 `2`, 합계가 `170000`이어야 해요. 전체 주문 금액은 `400000`이어야 해요.

마지막 쿼리의 `current_user`는 `app_reader`여야 해요. `current_database`는 `lab_orders`여야 해요. `server_encoding`은 `UTF8`이어야 해요.

이 검증은 단순 설치 확인보다 강해요. 서버 실행, 데이터 적재, 관계형 조인, 최소 권한 접속을 한 번에 확인하기 때문이에요.

### 실패했을 때 수정하는 법

`connection refused`가 나오면 서버가 실행 중인지와 포트가 맞는지부터 확인하세요.

```powershell
Test-NetConnection 127.0.0.1 -Port 5432
```

포트가 이미 사용 중이면 설치 화면 가운데 → [Port] 입력칸 → 사용하지 않는 포트인 `5433` 입력 → [Next] 버튼으로 설치해야 해요. 이미 설치했다면 서비스 설정을 임의로 바꾸기보다, 실제 실행 중인 포트를 먼저 확인하는 편이 안전해요.

`permission denied for table orders`가 나오면 관리자 계정으로 접속해 `GRANT SELECT ON ALL TABLES IN SCHEMA public TO app_reader;`를 다시 실행하세요. 새 테이블도 계속 읽게 해야 한다면 아래 기본 권한도 추가해요.

```sql
ALTER DEFAULT PRIVILEGES FOR ROLE postgres IN SCHEMA public
GRANT SELECT ON TABLES TO app_reader;
```

한글이 깨지면 클라이언트 인코딩부터 확인하세요. `psql` 안에서 아래를 실행하고, 결과가 `UTF8`이 아니면 설정을 바꾼 뒤 덤프를 다시 적재해요.

```sql
SHOW server_encoding;
SHOW client_encoding;
SET client_encoding TO 'UTF8';
```

---

## 4. FAQ: exactly 3 questions and answers

### Q1. PostgreSQL 설치 후 `psql: connection refused` 오류가 발생하면 무엇부터 확인해야 하나요?

먼저 PostgreSQL 서비스가 실행 중인지 확인해야 해요.  
Windows 화면 왼쪽 아래 → [시작] 버튼 → `서비스` 검색 → [서비스] 클릭 → `postgresql-x64-*` 항목을 찾아보세요.  
상태가 실행 중이 아니면 해당 항목을 오른쪽 클릭 → [시작]을 클릭해요.  
그다음 PowerShell에서 `Test-NetConnection 127.0.0.1 -Port 5432`를 실행해 포트 응답을 확인하세요.  
포트가 다르면 `psql` 명령의 `-p 5432` 부분을 실제 포트 번호로 바꾸면 돼요.  
서버가 꺼진 문제와 비밀번호가 틀린 문제는 전혀 다르므로, 연결 거부부터 해결하는 것이 순서예요.  

### Q2. 샘플 DB는 `postgres` 관리자 계정으로 적재해도 되나요?

초기 DB 생성과 덤프 적재는 `postgres`로 해도 괜찮아요.  
다만 Python 애플리케이션까지 `postgres`로 연결하면 안 돼요.  
관리자 계정은 테이블 삭제, Role 생성, DB 삭제 권한까지 가진 만능 열쇠와 같거든요.  
`psql` 화면에서 관리자 접속 후 `CREATE ROLE app_reader LOGIN;`을 실행하고, `\password app_reader`로 비밀번호를 설정하세요.  
이후 `GRANT CONNECT`, `GRANT USAGE`, `GRANT SELECT`를 필요한 범위에만 부여하면 돼요.  
포트폴리오에서도 관리자와 앱 계정을 분리하면 보안 설계 판단을 보여줄 수 있어요.  

### Q3. SQL 덤프 복원 중 권한 오류 또는 한글 인코딩 깨짐이 발생하면 어떻게 해결하나요?

먼저 덤프 형식을 구분해야 해요.  
`.sql` 파일은 PowerShell에서 `psql -d lab_orders -f .\sample_orders.sql` 형태로 복원해요.  
`pg_dump`의 custom archive 형식 파일은 `pg_restore -d lab_orders 파일명`을 사용해야 해요. [pg_restore 공식 문서](https://www.postgresql.org/docs/current/app-pgrestore.html)  
권한 오류는 덤프 안의 소유자 정보와 현재 복원 계정이 다를 때 많이 발생해요.  
로컬 샘플 환경에서는 관리자 계정으로 복원한 뒤, 애플리케이션 Role에는 필요한 `SELECT` 권한만 따로 부여하는 방식이 가장 재현하기 쉬워요.  
한글이 깨지면 `SHOW server_encoding;`과 `SHOW client_encoding;` 결과가 모두 `UTF8`인지 확인한 뒤, 원본 파일도 UTF-8로 저장해 다시 복원하세요.  

---

## 5. 결론 / Conclusion

설치 성공은 PostgreSQL 프로그램이 열리는지로 판단하면 부족해요. 실제 `psql` 접속, 샘플 DB 적재, 행 수와 조인 결과, 최소 권한 계정 접속까지 통과해야 해요.

- `postgres`는 설치와 관리에만 사용해요.
- Python 애플리케이션은 별도 Role로 접속해요.
- README에는 접속 명령, 포트, DB 이름, 검증 SQL을 남겨요.

다음 글에서는 Python 애플리케이션이 재사용할 수 있도록 `.env` 기반 PostgreSQL 접속 설정과 `psycopg` 연결 검증을 다룰 예정이에요.

이 글이 도움이 됐다면 북마크해두세요! 막히는 부분이 있으면 댓글로 남겨주시면 같이 해결해봐요.