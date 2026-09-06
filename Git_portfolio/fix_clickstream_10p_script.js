const fs = require('fs');
const source = fs.readFileSync('C:\\Git_portfolio\\create_clickstream_portfolio_10.js', 'utf8');
const updated = source
  .replace('MIN(main_category) AS first_category', 'MIN_BY(main_category, click_order) AS first_category')
  .replace('아래 수치는 세션별 클릭 수의 평균이며, 차이의 원인은 이 데이터만으로 설명할 수 없습니다.', '아래 수치는 세션별 클릭 수의 평균이며, 차트 데이터 라벨은 반올림해 표시했습니다.')
  .replace('공개_클릭스트림_사용자_탐색_행동_분석_10p.pptx', '공개_클릭스트림_사용자_탐색_행동_분석_10p_최종.pptx');
if (updated === source) throw new Error('No wording changes were applied.');
fs.writeFileSync('C:\\Git_portfolio\\create_clickstream_portfolio_10_final.js', updated);
