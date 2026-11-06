"""Create a standalone portfolio review page with original synthetic previews."""
import base64
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'reports/2026-10-19-followup'
SOURCE = ROOT / 'products/03-ecommerce-dashboard'

body = '''<!doctype html><html lang="ko"><meta charset="utf-8"><title>주문·재고 QA — 포트폴리오 검토안</title>
<style>body{font:18px/1.8 Arial,sans-serif;margin:0;background:#edf3f5;color:#18354c}main{max-width:1160px;margin:auto;padding:60px 36px}h1{font-size:44px;line-height:1.3}h2{margin-top:55px}figure{margin:30px 0;padding:22px;background:white}img{width:100%;height:auto}figcaption{font-size:16px;color:#4c606e}.tag{color:#136d65}table{border-collapse:collapse;width:100%}td,th{padding:16px;border-bottom:1px solid #b8c8cf;text-align:left}aside{padding:24px;background:#fff7e6}</style><main>
<p class="tag">AleFrontier / D3 / LOCAL REVIEW DRAFT</p>
<h1>주문 수를 세기 전에,<br>주문 행의 품질을 확인합니다.</h1>
<p>여러 판매 채널의 내보내기 파일에서는 한 주문이 여러 상품 행으로 나뉩니다. 행 수를 그대로 주문 수로 세거나 중복 행을 정상 매출로 합산하면 보기 좋은 대시보드도 잘못된 결과를 보여줍니다.</p>
<p>이 프로젝트는 입력 오류를 REVIEW로 드러내고, 유효한 주문 행만 집계하는 Excel 기반 주문·재고 템플릿입니다. 모든 화면은 합성 샘플이며 실제 매출이나 고객 성과를 뜻하지 않습니다.</p>
<h2>설계 판단</h2><table><tr><th>문제</th><th>구현한 처리</th><th>한계</th></tr>
<tr><td>여러 SKU가 같은 주문에 포함됨</td><td>Channel + OrderID로 주문을 구분하고 상품 행과 주문 건수를 분리</td><td>채널/주문 ID가 정확해야 함</td></tr>
<tr><td>완전히 같은 입력 행이 반복됨</td><td>8개 입력 필드가 같은 행은 모두 검토 대상으로 표시</td><td>정상 반복 구매 여부는 사람이 원본으로 확인</td></tr>
<tr><td>상태·수량·단가·날짜 오류</td><td>QA 행을 집계에서 제외하고 원본에 표시</td><td>결제대금 정산이나 원본 누락 검증은 아님</td></tr>
<tr><td>재고 보충 기준</td><td>현재고가 재주문 기준 이하인 SKU 표시</td><td>수요 예측과 자동 발주는 없음</td></tr></table>
<h2>합성 예시로 확인하는 동작</h2><p>Paid 상태에서 수량 2와 단가 10인 유효 행의 매출은 20입니다. 같은 주문의 다른 SKU는 별도 주문으로 중복 집계하지 않습니다. 동일한 전체 입력 행을 복제하면 두 행 모두 검토 대상으로 제외합니다. 음수 수량은 정상 판매로 포함하지 않습니다.</p>
'''
receipts = []
for name, caption in [('preview_Orders.png', '주문 입력과 QA 표시. 상품 행의 품질을 먼저 확인합니다.'), ('preview_Inventory.png', '재고 임계값을 확인하는 화면. 수요 예측 결과가 아닙니다.'), ('preview_Dashboard.png', '합성 샘플 대시보드. 전체 기간 KPI와 최근 12개월 그래프는 범위가 다릅니다.')]:
    payload = (SOURCE / name).read_bytes()
    encoded = base64.b64encode(payload).decode()
    body += f'<figure><img alt="{caption}" src="data:image/png;base64,{encoded}"><figcaption>{caption}</figcaption></figure>'
    receipts.append({'source': str(SOURCE / name), 'sha256': hashlib.sha256(payload).hexdigest(), 'transform': 'NONE_ORIGINAL_BYTES'})
body += '''<h2>검증 근거와 공개 범위</h2><p>구조·수식 검증은 verify_product.py, 합성 경계 사례는 qa/test_public_patterns.mjs와 독립 참조 계산기로 확인합니다. 이번 실행 결과는 같은 폴더의 ecommerce-structure.txt와 ecommerce-patterns.txt를 참조하십시오. 실행 실패가 있으면 통과로 간주하지 않습니다.</p><aside>로컬 검증은 실제 Google Sheets 가져오기, 실제 판매 채널 연동, 결제 정산을 증명하지 않습니다. 이 초안에는 판매용 워크북과 전체 상품 소스가 포함되지 않습니다. 게시 전 화면과 설명을 검토하고 공개 승인을 받아야 합니다.</aside><p>English summary: A synthetic order and inventory QA case study. It separates order lines from distinct orders, excludes flagged inputs from eligible totals, and exposes stock thresholds. It is not payment reconciliation or demand forecasting.</p></main></html>'''
with (OUT / 'D3-portfolio.html').open('x', encoding='utf-8') as target:
    target.write(body)
(OUT / 'D3-image-receipts.json').write_text(json.dumps(receipts, indent=2), encoding='utf-8')
assert body.count('data:image/png;base64,') == 3
assert '.xlsx' not in body
print('PASS: standalone portfolio, 3 unchanged synthetic previews, no workbook attachment')
