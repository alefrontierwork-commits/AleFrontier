# 엑셀 피벗 테이블 슬라이서 연동, 여러 시트 한 번에 필터링하는 법 (2026년 기준)

## 서론 / Introduction
서울·부산·대구 보고서를 보면서 월 필터를 각각 바꾸다 보면, 한 시트만 지난달로 남아 있는 실수가 생길 수 있어요. **월 슬라이서 하나를 세 피벗 테이블에 연결**하면 선택한 월을 함께 바꿀 수 있습니다.

이번에는 첨부한 실습 파일을 열고, 피벗 테이블을 처음 만드는 단계부터 따라갑니다. 마지막에는 8월 매출이 서울 **900,000원**, 부산 **974,000원**, 대구 **1,066,000원**으로 나오는지 확인할 거예요.

설명은 **Windows용 Microsoft 365 데스크톱 Excel**의 메뉴를 기준으로 합니다. 업데이트와 표시 언어에 따라 메뉴 이름이나 위치가 조금 다를 수 있습니다. Mac과 웹 Excel은 화면이 다르므로, 아래의 클릭 경로는 Windows에서 따라 해 주세요. 공식 기능 설명은 2026년 9월 18일 확인했습니다.

(EN) This exercise starts with the attached sample workbook and builds three branch reports from scratch. One month slicer will control all three reports. The click paths below use Microsoft 365 desktop Excel for Windows; menu labels can vary by version and platform.

## 본론1: 먼저 알아둘 네 가지 / Main Part 1: Key concepts
**원본 데이터**는 집계하기 전의 거래 목록입니다. 이번 파일에서는 ‘원본 데이터’ 시트의 한 행이 가상의 거래 한 건을 뜻합니다.

**표(Table)**는 Excel이 데이터 범위를 이름으로 관리하는 기능입니다. 이번 원본 표의 이름은 `SalesData`입니다. 표를 쓰면 원본 범위를 관리하기 편하지만, 표 형식이라는 이유만으로 서로 다른 피벗 테이블이 자동 연결되지는 않습니다.

**피벗 테이블(PivotTable)**은 거래 목록을 원하는 기준으로 묶어 합산하는 보고서입니다. 예를 들어 ‘상품’을 행에, ‘매출액’을 값에 넣으면 상품별 매출 합계를 볼 수 있습니다.

**슬라이서(Slicer)와 보고서 연결(Report Connections)**은 필터 버튼과 연결 대상 설정입니다. 월 슬라이서에서 ‘2026년 8월’을 누르면, 그 슬라이서에 연결한 피벗 테이블들이 8월 자료를 보여줍니다. 원본 시트의 거래 행을 삭제하거나 원본 표 자체를 함께 필터링하는 작업은 아닙니다. [Microsoft 공식 안내: 슬라이서와 보고서 연결](https://support.microsoft.com/en-us/office/use-slicers-to-filter-data-3517fa12-353e-4907-b94d-b8e9b500ee33)

**연결 조건도 알아두세요.** 이 글처럼 일반 표에서 만든 피벗 테이블은 동일한 피벗 캐시를 공유해야 슬라이서를 함께 사용할 수 있습니다. 캐시는 Excel이 피벗 집계에 쓰기 위해 보관하는 내부 데이터입니다. 원본 값이 똑같아 보여도 별도 범위나 별도 캐시로 만들면 연결 목록에 나타나지 않을 수 있어요.

Microsoft는 같은 원본의 피벗이 기본적으로 캐시를 공유하지만, 같은 원본이라도 캐시가 분리된 상태가 가능하다고 설명합니다. 초보 실습에서는 첫 피벗을 만든 뒤 복사하는 방식으로 구성하겠습니다. [Microsoft 공식 안내: 피벗 캐시 공유와 분리](https://support.microsoft.com/en-us/excel/unshare-a-data-cache-between-pivottable-reports)

(EN) The source table stores transactions; PivotTables summarize them; a slicer supplies a visible filter; Report Connections selects which PivotTables it controls. For the ordinary, non-Data-Model PivotTables used here, share the same PivotCache. Converting a range to a Table does not by itself repair separate caches. We will copy the first PivotTable to build the other two.

## 본론2: 실제 연습 — 세 지점 보고서의 월을 한 번에 바꾸기 / Main Part 2: One practical exercise

### 1단계. 파일을 열고 실습의 출발점 확인하기
이 페이지 아래 ‘실습용 예제 파일’에서 `pivot_slicer_practice_sample.xlsx`를 내려받아 Excel로 여세요. 원본을 보관하려면 먼저 ‘다른 이름으로 저장’으로 연습용 사본을 만듭니다.

시트는 화면 **아래쪽에 있는 이름 탭**입니다. 다음 여섯 개가 보이는지 확인하세요.
- 시작 안내: 파일에 들어 있는 간단한 사용 순서
- 원본 데이터: 세 지점의 거래를 한곳에 모은 표
- 서울 보고서, 부산 보고서, 대구 보고서: 피벗 테이블을 만들 공간
- 검증: 월·지점별 정답을 SUMIFS로 계산한 시트

**보고서 시트에 피벗이 없어도 정상입니다.** 이 파일에는 원본 표와 배치 안내, 검증 수식이 들어 있고, 실제 피벗 테이블과 슬라이서는 아래 순서대로 직접 만듭니다. 파일 안의 짧은 안내는 참고하고, 연결 구조를 맞추는 생성·복사 순서는 이 본문을 따라 해 주세요.

이번에 완성할 구조는 아래와 같습니다.
```text
원본 데이터의 SalesData 표
  ├ 서울 보고서의 ptSeoul : 지점 = 서울
  ├ 부산 보고서의 ptBusan : 지점 = 부산
  └ 대구 보고서의 ptDaegu : 지점 = 대구

월 슬라이서 1개 → 위의 피벗 테이블 3개에 연결
```
**월은 함께 바꾸고, 지점은 보고서마다 다르게 유지**하는 것이 목표입니다. 이 연습에서는 지점 슬라이서를 세 보고서에 공통 연결하지 않습니다.

### 2단계. 원본 표의 이름과 열 확인하기
1. 아래쪽 ‘원본 데이터’ 탭을 클릭합니다.
2. 데이터 안쪽의 **A7 셀**을 클릭합니다. A7은 A열과 7행이 만나는 칸입니다. 왼쪽 위 이름 상자에 `A7`을 입력하고 Enter를 눌러도 이동할 수 있습니다.
3. 상단에 나타나는 ‘테이블 디자인’ 탭을 엽니다.
4. ‘테이블 이름’이 **SalesData**인지 확인합니다.

파일의 표 범위는 **A6:H96**입니다. 6행이 제목이고, 7행부터 96행까지 거래 90건이 들어 있습니다. 2026년 4월부터 8월까지의 가상 자료예요.

왼쪽부터 ‘거래일·월·지점·주문번호·고객명·상품·수량·매출액’ 열이 있습니다. 이번 집계에서는 **월·지점·상품·매출액**을 사용합니다.

‘월’에는 `2026년 8월`처럼 연도와 월을 합친 **문자**가 들어 있습니다. 이 열을 그대로 슬라이서에 넣으면 됩니다. ‘거래일’을 따로 월별 그룹으로 묶을 필요는 없습니다. ‘매출액’은 거래 행의 금액이므로 **수량을 다시 곱하지 않습니다.**

‘테이블 디자인’이 안 보이면 A7을 다시 클릭해 보세요. 첨부 파일의 원본은 이미 표이므로 Ctrl+T로 다시 만들 필요가 없습니다.

### 3단계. 서울 보고서에 첫 피벗 테이블 만들기
1. ‘원본 데이터’의 A7을 선택한 상태에서 상단 **삽입 → 피벗 테이블**을 누릅니다. 하위 메뉴가 나오면 ‘테이블/범위에서’를 선택합니다.
2. 창의 ‘표/범위’가 **SalesData**인지 확인합니다. 다른 값이면 `SalesData`를 입력합니다.
3. 보고서를 놓을 위치는 **기존 워크시트**를 선택합니다.
4. ‘위치’ 칸을 클릭하고 아래 값을 입력합니다.
```text
'서울 보고서'!$A$15
```
5. **‘이 데이터를 데이터 모델에 추가’는 선택하지 않습니다.** 이번 실습은 일반 표 기반 피벗을 사용합니다.
6. ‘확인’을 누릅니다.

위치가 어려우면 창의 위치 선택 버튼을 누른 뒤 ‘서울 보고서’ 탭의 A15를 클릭해도 됩니다. A15 아래는 실습 공간이므로 위쪽의 안내 문구를 덮어쓰지 않습니다.

**이 단계의 정상 화면:** ‘서울 보고서’에 빈 피벗 자리와 ‘피벗 테이블 필드’ 목록이 나타납니다. 아직 금액이 없는 것은 정상이에요. 필드 목록이 안 보이면 빈 피벗 안쪽을 클릭하고 ‘피벗 테이블 분석 → 필드 목록’을 선택하세요. [Microsoft 공식 안내: 피벗 만들기와 필드 배치](https://support.microsoft.com/en-US/Excel/get-started/create-a-pivottable-to-analyze-worksheet-data)

### 4단계. 상품별 매출을 배치하고 서울만 남기기
필드 목록의 이름을 아래쪽 영역으로 **하나씩 끌어다 놓습니다.**
- **상품 → 행**: 상품 이름을 세로로 나열합니다.
- **매출액 → 값**: 각 상품의 매출액을 합산합니다.
- **지점 → 필터**: 서울·부산·대구 중 어느 지점을 볼지 정합니다.
- **열 영역 → 비워 둡니다.** 월도 아직 배치하지 않습니다. 나중에 슬라이서로 선택합니다.

값 영역에 ‘매출액 합계’ 또는 ‘합계: 매출액’이 보여야 합니다. ‘매출액 개수’로 보이면 값 영역의 해당 필드 메뉴에서 **값 필드 설정 → 값 요약 기준 → 합계**를 선택하세요. 직접 만든 자료에서 개수가 기본으로 잡혔다면 원본 금액에 문자가 섞였는지도 확인해야 합니다.

피벗 위쪽의 ‘지점’ 오른쪽 필터 버튼을 누릅니다. **서울 하나만 선택**하고 ‘확인’을 누르세요. 여러 항목 선택이 켜져 있다면 부산·대구가 함께 체크되지 않았는지 확인합니다.

이어서 피벗 안쪽 셀을 클릭하고, **피벗 테이블 분석 → 피벗 테이블 이름**에 `ptSeoul`을 입력한 뒤 Enter를 누릅니다. ‘서울 보고서’는 시트 이름, ‘ptSeoul’은 그 시트 안에 있는 피벗 객체의 이름입니다. 나중에 연결 목록에서 구별하려고 이름을 붙이는 거예요.

금액은 값 필드 설정의 ‘표시 형식’에서 숫자, 소수 자릿수 0, 천 단위 구분 기호를 선택하면 읽기 쉽습니다. 표시 형식만 바꾸는 것이므로 합계 자체는 달라지지 않습니다.

**확인할 결과:** 아직 월을 고르지 않았으므로 서울의 4~8월 전체 합계인 **4,906,000원**이 보여야 합니다. 8월 금액 900,000원은 슬라이서를 만든 뒤 확인합니다.

### 5단계. 첫 피벗을 복사해서 부산·대구 보고서 만들기
세 피벗의 연결 구조를 맞추기 위해, 이번에는 삽입 메뉴로 새 피벗을 각각 만들지 않고 **완성한 서울 피벗 전체를 복사**합니다.

**부산 보고서 만들기**
1. 서울 피벗 안쪽을 클릭합니다.
2. 상단 **피벗 테이블 분석 → 선택 → 전체 피벗 테이블**을 선택합니다.
3. Ctrl+C를 누릅니다. 상품 이름이나 금액 몇 칸만 선택하지 말고, 피벗 전체가 선택됐는지 확인하세요.
4. 아래쪽 ‘부산 보고서’ 탭을 누르고 **A15**를 클릭합니다.
5. Ctrl+V로 일반 붙여넣기합니다. ‘값만 붙여넣기’를 하면 피벗 기능이 사라지므로 사용하지 않습니다.
6. 붙여넣은 피벗의 ‘지점’ 필터를 **서울에서 부산으로** 바꿉니다.
7. 피벗 이름을 **ptBusan**으로 바꿉니다.

**대구 보고서 만들기**
1. 다시 ‘서울 보고서’로 돌아가 서울 피벗 전체를 같은 방법으로 복사합니다.
2. ‘대구 보고서’의 **A15**에 일반 붙여넣기합니다.
3. 지점 필터를 **대구**로 바꿉니다.
4. 피벗 이름을 **ptDaegu**로 바꿉니다.

복사 직후에는 서울 필터도 함께 복사됩니다. **시트 이름만 부산·대구로 바꿔도 지점 필터가 바뀌는 것은 아닙니다.** 각 보고서에서 지점 선택을 직접 확인하세요.

아직 월 필터가 없는 상태의 정답은 서울 **4,906,000원**, 부산 **4,814,000원**, 대구 **4,980,000원**입니다. 세 시트가 모두 서울 금액이면 복사한 피벗의 지점 필터부터 확인합니다.

### 6단계. 월 슬라이서를 넣고 세 피벗에 연결하기
1. ‘서울 보고서’로 이동해 **피벗 안쪽 셀**을 클릭합니다.
2. **피벗 테이블 분석 → 슬라이서 삽입**을 선택합니다. 버전에 따라 ‘삽입 → 슬라이서’에서도 찾을 수 있습니다.
3. 항목 목록에서 **월만 체크**하고 ‘확인’을 누릅니다.
4. 월 버튼이 들어 있는 상자가 생기면 제목이나 테두리를 잡아 피벗과 겹치지 않는 **G15 부근**으로 옮깁니다.
5. 슬라이서의 테두리나 제목 쪽을 오른쪽 클릭하고 **보고서 연결**을 엽니다. 상단 ‘슬라이서’ 탭의 ‘보고서 연결’도 같은 목적의 메뉴입니다.
6. 연결 목록에서 **ptSeoul·ptBusan·ptDaegu 세 개를 모두 체크**하고 ‘확인’을 누릅니다.

여기서 ‘월’은 원본 표의 열 이름입니다. 기존에 만든 피벗의 행이나 열 영역에 월이 없어도 슬라이서 필드로 선택할 수 있습니다.

**목록에 세 피벗이 보이는지 먼저 확인하세요.** 하나라도 없으면 체크로 추가할 대상 자체가 없는 상태입니다. 아래 FAQ 1의 연결 구조 점검을 먼저 진행합니다. 표로 변환하거나 새로 고침만 반복하는 것으로 해결된다고 단정할 수는 없습니다.

### 7단계. 8월을 선택하고 세 지점의 정답 확인하기
월 슬라이서에서 **‘2026년 8월’ 버튼 하나만 선택**합니다. 여러 월이 선택돼 있다면 슬라이서 위쪽의 다중 선택 모드를 끄고 8월을 다시 클릭하세요.

서울 보고서의 총합계를 확인한 뒤, 부산 보고서와 대구 보고서의 아래쪽 시트 탭을 차례로 누릅니다. 다른 시트에 슬라이서가 없어도, 보고서 연결이 되어 있으면 같은 월 조건이 적용됩니다.

**8월 총합계의 정답**
- 서울 보고서: **900,000원**
- 부산 보고서: **974,000원**
- 대구 보고서: **1,066,000원**
- 세 지점 합계: **2,940,000원**

‘서울 900,000원’이 어떻게 나왔는지 상품별로 확인해 보세요. 표시 순서는 정렬 설정에 따라 다를 수 있습니다.
```text
노트북 거치대   117,000
모니터 암        89,000
무선 키보드     207,000
사무용 의자     290,000
웹캠            99,000
USB-C 허브       98,000
총합계         900,000
```
연결 여부는 **7월로 한 번 더 바꿔서** 확인합니다. 정답은 서울 **1,066,000원**, 부산 **900,000원**, 대구 **974,000원**입니다. 확인 후 8월로 돌려놓으세요.

이 샘플은 매월 세 지점 합계가 2,940,000원으로 같습니다. 따라서 **전체 합계만 같다고 연동 성공으로 판단하면 안 됩니다.** 서울·부산·대구 각각의 금액이 해당 월의 정답으로 바뀌는지 봐야 합니다.

지점 필터에는 계속 서울·부산·대구가 표시되는 것이 정상입니다. 이번 배치에는 월 보고서 필터를 따로 넣지 않았으므로, 피벗 위쪽에서 월 필터 표시를 찾을 필요는 없습니다. 선택한 월은 슬라이서 버튼에서, 적용 결과는 각 피벗의 숫자에서 확인합니다.

### 8단계. 검증 시트와 SUMIFS로 숫자 대조하기
‘검증’ 탭으로 이동합니다. **A10에는 ‘2026년 8월’**, **B10·C10·D10에는 서울·부산·대구의 8월 합계**가 있습니다. 세 피벗의 총합계를 이 셀들과 각각 대조하세요.

검증 시트의 월별 표는 슬라이서를 누를 때마다 함께 필터링되는 보고서가 아닙니다. 월별 정답을 미리 계산해 둔 비교표예요. 7월을 선택했다면 9행, 8월을 선택했다면 10행과 비교합니다.

예를 들어 **B10**을 클릭하면 수식 입력줄에 다음 수식이 보입니다.
```excel
=SUMIFS('원본 데이터'!$H$7:$H$96,'원본 데이터'!$B$7:$B$96,$A10,'원본 데이터'!$C$7:$C$96,B$5)
```
SUMIFS는 **여러 조건을 모두 만족하는 행의 금액을 합산**하는 함수입니다. 위 수식을 앞에서부터 읽으면 다음 뜻입니다.
1. `'원본 데이터'!$H$7:$H$96`: 더할 금액이 들어 있는 매출액 범위입니다.
2. `'원본 데이터'!$B$7:$B$96,$A10`: 월 열이 A10의 ‘2026년 8월’과 같은 행을 찾습니다.
3. `'원본 데이터'!$C$7:$C$96,B$5`: 그중 지점 열이 B5의 ‘서울’과 같은 행만 남깁니다.
4. 두 조건을 모두 만족하는 금액을 더하면 **900,000**이 됩니다.

느낌표 `!` 앞은 시트 이름이고, 뒤는 셀 주소입니다. `$A10`은 복사할 때 A열을 고정하고, `B$5`는 5행을 고정합니다. `$H$7:$H$96`처럼 열과 행 모두에 달러 기호가 붙으면 복사해도 범위가 움직이지 않습니다. [Microsoft 공식 안내: SUMIFS 함수](https://support.microsoft.com/en-au/excel/functions/sumifs-function)

같은 계산을 표 이름으로 쓰면 아래처럼 읽을 수 있어요. 직접 입력해 보고 싶다면 ‘검증’ 시트의 비어 있는 **J5**에 ‘서울 8월 직접 검산’, **J6**에 다음 수식을 입력하세요.
```excel
=SUMIFS(SalesData[매출액],SalesData[월],"2026년 8월",SalesData[지점],"서울")
```
`SalesData[매출액]`은 ‘SalesData 표의 매출액 열’이라는 뜻입니다. J6 결과도 **900,000**이어야 합니다. 이 수식은 8월·서울을 직접 지정했기 때문에 **슬라이서를 7월로 바꿔도 8월 검산값을 유지**합니다.

**원본을 늘릴 때의 주의점:** 첨부 파일의 기존 B6:D10 수식은 96행까지의 고정 범위입니다. 97행 이후에 거래를 추가하면 기존 검증 수식은 새 행을 포함하지 않습니다. 반복해서 사용할 때는 해당 수식을 다음 형태로 바꾸고, 가로·세로로 복사해 두세요.
```excel
=SUMIFS(SalesData[매출액],SalesData[월],$A6,SalesData[지점],B$5)
```
위 수식은 **B6에 입력할 형태**입니다. B6을 복사해 B6:D10 전체에 붙여넣으면 월은 A열, 지점은 5행에서 읽고, 집계 대상은 표가 늘어나는 만큼 함께 확장됩니다. 새 월은 검증 표에도 해당 월 행을 추가해야 합니다. 우선 원본 90행으로 실습할 때는 기존 검증 수식을 그대로 사용해도 됩니다.

### 9단계. 다른 시트에서도 월을 바꾸고 싶다면
필수 연결 검증이 끝났다면, 같은 월 슬라이서를 다른 보고서에도 복사할 수 있습니다.
1. 서울 보고서의 슬라이서 **버튼이 아닌 테두리**를 클릭해 개체 전체를 선택합니다.
2. Ctrl+C를 누르고 ‘부산 보고서’로 이동해 Ctrl+V로 붙여넣습니다.
3. 피벗을 가리지 않는 곳으로 옮깁니다. 대구 보고서에도 같은 방법으로 붙여넣습니다.
4. 부산 시트의 복사본에서 ‘2026년 7월’을 선택합니다.
5. 서울·대구의 슬라이서 선택 상태와 세 피벗 합계도 7단계의 7월 정답으로 바뀌는지 확인합니다.

같은 통합 문서 안에서 복사한 슬라이서는 공유된 필터 상태를 조작하는 용도입니다. 보고서마다 월을 따로 비교하려는 경우에는 이 공통 연결 구조가 목적에 맞지 않습니다.

### 10단계. 필터 해제와 새 데이터 반영하기
월 슬라이서 오른쪽 위의 **필터 지우기** 버튼을 누르면 월 선택이 해제됩니다. 이때 세 보고서의 지점 필터는 유지되므로, 5단계에서 확인한 각 지점의 4~8월 전체 합계로 돌아가야 합니다. Ctrl 키를 누르며 월 버튼을 클릭하면 여러 월을 함께 선택할 수도 있습니다.

원본에 새 거래를 넣을 때는 ‘원본 데이터’의 SalesData 표 바로 아래에 같은 열 순서로 입력하고, 새 행이 **표 범위 안에 포함됐는지** 먼저 확인하세요. ‘월’ 열의 `2026년 9월` 같은 값도 빠뜨리지 않습니다.

그다음 **데이터 → 모두 새로 고침**으로 피벗이 원본을 다시 읽게 합니다. 자동 새로 고침 지원 여부는 버전과 설정에 따라 달라질 수 있으므로, 이 실습에서는 직접 새로 고침하는 순서로 확인합니다. 필터가 8월로 남아 있으면 새 9월 거래는 합계에 보이지 않으므로 월 선택도 바꾸세요. [Microsoft 공식 안내: 피벗 새로 고침](https://support.microsoft.com/en-US/Excel/refresh-pivottable-data)

마지막으로 새 월의 지점별 합계를 SUMIFS와 비교합니다. 원본 표 확장, 피벗 새로 고침, 검증 수식의 집계 범위는 각각 확인해야 합니다.

### English walkthrough — the same exercise
Keep the Korean worksheet and field names exactly as supplied in the file.
1. Open the attached workbook in desktop Excel for Windows and save a practice copy. The branch sheets are placeholders; the file does not contain prebuilt PivotTables or slicers.
2. On ‘원본 데이터’, click A7 and confirm the Table Name is `SalesData`. The table occupies A6:H96 and contains 90 synthetic transactions. The ‘월’ field contains text labels such as `2026년 8월`; ‘매출액’ already contains the transaction amount.
3. Insert a PivotTable from SalesData. Choose Existing Worksheet and enter `'서울 보고서'!$A$15`. Leave ‘Add this data to the Data Model’ unchecked.
4. Drag ‘상품’ to Rows, ‘매출액’ to Values, and ‘지점’ to Filters. Leave Columns empty. Confirm that Values uses Sum, select ‘서울’ in the branch filter, and name the PivotTable `ptSeoul`. Its unfiltered-month total is 4,906,000.
5. Select the entire PivotTable using PivotTable Analyze → Select → Entire PivotTable. Copy it and use ordinary paste at A15 on ‘부산 보고서’. Change the branch filter to ‘부산’ and the PivotTable name to `ptBusan`. Repeat from the original for ‘대구 보고서’, using ‘대구’ and `ptDaegu`. Their totals before month filtering are 4,814,000 and 4,980,000.
6. Select the Seoul PivotTable and insert a slicer for ‘월’ only. Open Report Connections and check all three named PivotTables. If one is missing, resolve its source/cache structure before continuing.
7. Select only `2026년 8월`. Expected totals are Seoul 900,000, Busan 974,000, and Daegu 1,066,000. Switch to `2026년 7월`: the totals should become 1,066,000, 900,000, and 974,000. The combined total is identical in both months, so verify each branch separately.
8. On ‘검증’, compare August with B10:D10 and July with B9:D9. These cells calculate source-based monthly totals and do not follow the slicer. The SUMIFS formulas above explain both the existing fixed ranges and an expandable Table-reference alternative.
9. Optionally copy the slicer object to the other sheets. Select its border before copying, then test a month change from a copied slicer and check every report.
10. Clear the month filter to restore each branch's full-period total. For new transactions, confirm that SalesData expands, populate the month labels, refresh all PivotTables, and extend the verification formulas/month rows as needed.

## FAQ

**Q1. 다른 시트의 피벗 테이블이 ‘보고서 연결’ 목록에 없어요.**
시트 위치만의 문제는 아닙니다. 같은 통합 문서 안에 있는지, 같은 원본을 쓰는지, 이번 실습의 일반 피벗과 데이터 모델 피벗이 섞이지 않았는지 확인하세요. 같은 원본처럼 보여도 캐시가 분리돼 있을 수 있습니다.

초보 실습에서는 이미 연결되는 피벗 전체를 복사해서 **비어 있는 새 위치**에 붙여넣고, 지점 필터와 이름을 바꿔 보세요. 기존 보고서는 새 피벗이 연결되고 금액도 맞는지 확인한 뒤 정리합니다. ‘표로 바꾸기 + 새로 고침’만으로 분리된 캐시가 합쳐진다고 보장할 수는 없습니다.

(EN) Check the workbook, source and PivotTable type. Identical-looking data does not guarantee a shared cache. Copy a working PivotTable into an empty location, change its branch/name, and verify connections before replacing an existing report.

**Q2. 목록에는 있는데 한 보고서만 안 바뀌거나 숫자가 달라요.**
먼저 월 슬라이서의 보고서 연결에서 해당 피벗이 체크되어 있는지 확인합니다. 이어서 월이 하나만 선택됐는지, 각 피벗의 지점이 서울·부산·대구로 제대로 지정됐는지 확인하세요.

값 영역이 ‘합계’인지, 상품에 별도 필터가 걸려 있지 않은지도 봅니다. 원본을 바꿨다면 모두 새로 고침한 뒤 같은 월·같은 지점의 SUMIFS와 비교하세요. 필터를 연결해도 중복 거래나 잘못 입력된 금액까지 자동으로 고쳐지지는 않습니다.

(EN) Confirm the connection checkbox, selected month, branch filter, Sum aggregation and any product filters. Refresh after source changes, then compare identical conditions with SUMIFS. A shared slicer does not validate the source transactions.

**Q3. 서울·부산·대구 원본 데이터가 각각 다른 시트에 있어도 되나요?**
이번 방식으로 진행하려면 먼저 세 지점의 거래를 **열 구성이 같은 하나의 표**로 모으고, 각 행에 ‘지점’을 적습니다. 그 통합 표에서 첫 피벗을 만든 다음 복사해 지점별 보고서를 구성하면 됩니다.

서로 독립된 세 원본 표를 보고서 연결 체크만으로 합치는 기능은 아닙니다. 실제 업무에서 자료를 자주 합쳐야 한다면 Power Query로 행을 추가해 통합하는 방법을 별도로 검토할 수 있습니다. 원본 데이터 통합은 이번 실습 범위 밖이며, 첨부 파일에는 이미 세 지점 거래가 한 표에 모여 있습니다.

(EN) For this workflow, consolidate the branch transactions into one table with a branch column. Report Connections does not combine three independent source tables. The provided workbook already has a consolidated source.

## 결론 / Conclusion
이제 월 슬라이서에서 8월을 고르면 세 보고서가 함께 8월로 바뀌고, 각 보고서는 자신의 지점만 보여줍니다.

연동을 확인할 때는 **연결 대상·선택한 월·지점별 합계**를 순서대로 보세요. 슬라이서는 필터를 맞춰 주는 도구이고, 숫자가 맞는지는 원본과 SUMIFS로 따로 확인해야 합니다.

**마지막 확인 목록**
- 세 피벗은 동일한 원본과 공유 캐시를 사용하는가?
- 월 슬라이서에 ptSeoul·ptBusan·ptDaegu가 모두 연결됐는가?
- 각 피벗의 지점 필터가 서울·부산·대구로 다르게 설정됐는가?
- 8월과 7월을 번갈아 선택했을 때 각 지점의 정답과 일치하는가?
- 데이터를 추가했다면 표 범위·새로 고침·검증 수식 범위까지 확인했는가?

진행하다 막혔다면 사용 중인 Excel 버전과 멈춘 단계 번호를 댓글로 남겨 주세요.

(EN) One month slicer now controls three branch-specific reports. Confirm the connections and branch filters, test two months, and reconcile the results with SUMIFS. After adding data, check table expansion, refresh and verification coverage.

#Microsoft365 #Office365 #엑셀피벗테이블 #슬라이서연동 #엑셀실무팁 #피벗테이블필터 #엑셀보고서
