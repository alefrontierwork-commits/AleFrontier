import fs from "node:fs/promises";
import { SpreadsheetFile, Workbook } from "@oai/artifact-tool";

const outputDir = "C:/AleFrontier/outputs/pivot-slicer-practice";
const workbook = Workbook.create();
const guide = workbook.worksheets.add("시작 안내");
const data = workbook.worksheets.add("원본 데이터");
const seoul = workbook.worksheets.add("서울 보고서");
const busan = workbook.worksheets.add("부산 보고서");
const daegu = workbook.worksheets.add("대구 보고서");
const check = workbook.worksheets.add("검증");
const sheets = [guide, data, seoul, busan, daegu, check];
for (const sheet of sheets) { sheet.showGridLines = false; }

const navy = "#1F4E78";
const blue = "#D9EAF7";
const lightBlue = "#EAF3F8";
const border = { preset: "all", style: "thin", color: "#D9E2F3" };
const font = { name: "Arial", size: 10, color: "#1F2937" };
function title(sheet, text) {
  sheet.getRange("A2").values = [[text]];
  sheet.getRange("A2").format = { font: { name: "Arial", size: 14, bold: true, color: navy }, verticalAlignment: "center" };
  sheet.getRange("A3:H3").format.borders = { bottom: { style: "thin", color: navy } };
}
function header(sheet, range) {
  sheet.getRange(range).format = { fill: navy, font: { name: "Arial", size: 10, bold: true, color: "#FFFFFF" }, horizontalAlignment: "center", verticalAlignment: "center", borders: { preset: "all", style: "thin", color: "#FFFFFF" } };
}

title(guide, "피벗 테이블 슬라이서 연동 실습 파일");
guide.getRange("A5:B12").values = [
  ["사용 방법", ""],
  ["1", "원본 데이터 시트의 표 안을 클릭합니다."],
  ["2", "삽입 > 피벗 테이블을 선택하고 이 통합 문서를 원본으로 사용합니다."],
  ["3", "피벗 테이블 3개를 만들되 모두 SalesData 표를 원본으로 지정합니다."],
  ["4", "각 피벗에 월을 필터 또는 슬라이서 필드로 추가합니다."],
  ["5", "슬라이서를 선택하고 보고서 연결에서 3개 피벗을 모두 체크합니다."],
  ["6", "2026년 8월을 선택한 뒤 검증 시트의 합계와 대조합니다."],
  ["참고", "서울·부산·대구 보고서 시트는 피벗 테이블을 놓을 자리입니다. 모든 이름·거래·연락처는 가상 예시입니다."],
];
guide.getRange("A5:B12").format = { font, verticalAlignment: "center", wrapText: true };
guide.getRange("A5:B5").format = { fill: blue, font: { name: "Arial", size: 10, bold: true, color: navy }, borders: border };
guide.getRange("A6:A11").format = { font: { name: "Arial", size: 10, bold: true, color: navy }, horizontalAlignment: "center" };
guide.getRange("A12:B12").format = { fill: "#FFF2CC", font: { name: "Arial", size: 10, italic: true, color: "#5F4B00" }, wrapText: true };
guide.getRange("A5:B12").format.borders = border;
guide.getRange("A:A").format.columnWidth = 12;
guide.getRange("B:B").format.columnWidth = 92;
guide.getRange("5:12").format.rowHeight = 25;
guide.getRange("B12").format.rowHeight = 42;

title(data, "원본 데이터: 지점별 월간 매출");
data.getRange("A4").values = [["모든 데이터는 가상 예시입니다. 이 표(SalesData)를 공통 원본으로 사용하세요."]];
data.getRange("A4:H4").merge();
data.getRange("A4").format = { font: { name: "Arial", size: 10, italic: true, color: "#5B6470" } };
const headers = [["거래일", "월", "지점", "주문번호", "고객명", "상품", "수량", "매출액"]];
data.getRange("A6:H6").values = headers;
header(data, "A6:H6");
const branches = ["서울", "부산", "대구"];
const customers = ["김하늘", "이도윤", "박서연", "최민준", "정유진", "한지후"];
const products = [["사무용 의자", 145000], ["모니터 암", 89000], ["무선 키보드", 69000], ["USB-C 허브", 49000], ["웹캠", 99000], ["노트북 거치대", 39000]];
const rows = [];
let order = 1001;
for (let month = 4; month <= 8; month++) {
  for (let b = 0; b < branches.length; b++) {
    for (let i = 0; i < 6; i++) {
      const product = products[(i + month + b) % products.length];
      const qty = 1 + ((i * 2 + b + month) % 3);
      rows.push([new Date(2026, month - 1, 3 + i * 4), `2026년 ${month}월`, branches[b], `ORD-26-${String(order++)}`, customers[(i * 2 + b) % customers.length], product[0], qty, product[1] * qty]);
    }
  }
}
data.getRange(`A7:H${6 + rows.length}`).values = rows;
data.getRange(`A7:A${6 + rows.length}`).format.numberFormat = "yyyy-mm-dd";
data.getRange(`G7:G${6 + rows.length}`).format.numberFormat = "#,##0";
data.getRange(`H7:H${6 + rows.length}`).format.numberFormat = "₩#,##0";
data.getRange(`A6:H${6 + rows.length}`).format.borders = border;
data.tables.add(`A6:H${6 + rows.length}`, true, "SalesData").style = "TableStyleMedium2";
data.freezePanes.freezeRows(6);
for (const [col, width] of [["A:A", 14], ["B:B", 14], ["C:C", 10], ["D:D", 15], ["E:E", 12], ["F:F", 18], ["G:G", 10], ["H:H", 15]]) data.getRange(col).format.columnWidth = width;

function report(sheet, branch) {
  title(sheet, `${branch} 지점 피벗 테이블 실습`);
  sheet.getRange("A5:B9").values = [
    ["피벗 테이블 배치 안내", ""],
    ["권장 행", "상품"],
    ["권장 값", "매출액 합계"],
    ["권장 필터", "월"],
    ["공통 원본", "원본 데이터!SalesData"],
  ];
  sheet.getRange("A5:B9").format = { font, verticalAlignment: "center", borders: border };
  sheet.getRange("A5:B5").format = { fill: blue, font: { name: "Arial", size: 10, bold: true, color: navy }, borders: border };
  sheet.getRange("A6:A9").format.font = { name: "Arial", size: 10, bold: true, color: navy };
  sheet.getRange("A12").values = [["여기에 피벗 테이블을 삽입하세요. 피벗 테이블 필터에서 지점을 선택하거나 지점 필드를 필터에 넣어 이 지점만 표시합니다."]];
  sheet.getRange("A12:H13").merge();
  sheet.getRange("A12").format = { fill: lightBlue, font: { name: "Arial", size: 10, italic: true, color: "#305496" }, wrapText: true, verticalAlignment: "center" };
  sheet.getRange("A:A").format.columnWidth = 24;
  sheet.getRange("B:B").format.columnWidth = 34;
}
report(seoul, "서울"); report(busan, "부산"); report(daegu, "대구");

title(check, "검증: SUMIFS와 피벗 합계 대조");
check.getRange("A5:D5").values = [["월", "서울", "부산", "대구"]];
header(check, "A5:D5");
const months = [4, 5, 6, 7, 8].map(m => [`2026년 ${m}월`]);
check.getRange("A6:A10").values = months;
check.getRange("B6").formulas = [["=SUMIFS('원본 데이터'!$H$7:$H$96,'원본 데이터'!$B$7:$B$96,$A6,'원본 데이터'!$C$7:$C$96,B$5)"]];
check.getRange("B6:D10").fillRight();
check.getRange("B6:D10").fillDown();
check.getRange("A11:D11").values = [["전체 합계", null, null, null]];
check.getRange("B11").formulas = [["=SUM(B6:B10)"]]; check.getRange("B11:D11").fillRight();
check.getRange("A5:D11").format.borders = border;
check.getRange("B6:D11").format.numberFormat = "₩#,##0";
check.getRange("A11:D11").format = { fill: "#D9EAD3", font: { name: "Arial", size: 10, bold: true, color: "#274E13" }, borders: border };
check.getRange("F5:G10").values = [
  ["검증 방법", ""],
  ["1", "각 피벗의 2026년 8월 매출 합계를 확인합니다."],
  ["2", "이 시트의 2026년 8월 행과 비교합니다."],
  ["3", "슬라이서 선택 후 세 피벗이 동시에 바뀌는지 확인합니다."],
  ["4", "불일치하면 보고서 연결과 원본 데이터가 같은지 점검합니다."],
  ["", ""],
];
check.getRange("F5:G9").format = { font, wrapText: true, verticalAlignment: "center", borders: border };
check.getRange("F5:G5").format = { fill: blue, font: { name: "Arial", size: 10, bold: true, color: navy }, borders: border };
check.getRange("F6:F9").format = { font: { name: "Arial", size: 10, bold: true, color: navy }, horizontalAlignment: "center" };
for (const [col, width] of [["A:A", 15], ["B:D", 17], ["F:F", 12], ["G:G", 48]]) check.getRange(col).format.columnWidth = width;

workbook.recalculate();
const tableCheck = await workbook.inspect({ kind: "table", range: "검증!A5:D11", include: "values,formulas", tableMaxRows: 10, tableMaxCols: 4 });
console.log(tableCheck.ndjson);
const errorCheck = await workbook.inspect({ kind: "match", searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!", options: { useRegex: true, maxResults: 100 }, summary: "final formula error scan" });
console.log(errorCheck.ndjson);
const preview = await workbook.render({ sheetName: "검증", range: "A2:G11", scale: 1.5, format: "png" });
await fs.writeFile(`${outputDir}/verification_preview.png`, new Uint8Array(await preview.arrayBuffer()));
const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(`${outputDir}/pivot_slicer_practice_sample.xlsx`);
