"""Build local review cards and verify four explicit buyer packages."""
import base64
import hashlib
import html
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'reports/2026-10-19-followup'
PRODUCTS = [
    ('01-data-cleaning-toolkit', 'Data Cleaning Toolkit', 'Review dates. Keep an audit trail.', 'preview_input.png', ['data_cleaning_toolkit.xlsx', 'cleaning_script.gs', 'QUICK_START.md']),
    ('02-budget-tracker', 'Budget & Expense Tracker', 'Track spending by month and category.', 'preview_Dashboard.png', ['budget_expense_tracker.xlsx', 'budget_tracker_script.gs', 'QUICK_START.md']),
    ('03-ecommerce-dashboard', 'Order & Inventory Dashboard', 'Review order quality and stock thresholds.', 'preview_Dashboard.png', ['ecommerce_order_inventory_dashboard.xlsx', 'QUICK_START.md', 'PRODUCT_SCOPE.md']),
    ('04-ai-automation-starter', 'AI Automation Starter', 'Validate a brief before human review.', None, ['workflow_checker.py', 'workflow_template.json', 'QUICK_START.md', 'PROMPT_LIBRARY.md', 'EXAMPLES.md']),
]


def main():
    OUT.mkdir(exist_ok=True)
    receipts, cards = [], []
    for folder, title, subtitle, preview, files in PRODUCTS:
        source = ROOT / 'products' / folder
        package = OUT / (folder + '-review.zip')
        with ZipFile(package, 'x', ZIP_DEFLATED) as archive:
            for name in files:
                archive.write(source / name, name)
        with ZipFile(package) as archive:
            assert archive.namelist() == files and archive.testzip() is None
            for name in files:
                assert archive.read(name) == (source / name).read_bytes()
        receipts.append({'package': package.name, 'sha256': hashlib.sha256(package.read_bytes()).hexdigest(), 'files': {name: hashlib.sha256((source / name).read_bytes()).hexdigest() for name in files}, 'status': 'LOCAL_REVIEW_NOT_RELEASED'})
        if preview:
            encoded = base64.b64encode((source / preview).read_bytes()).decode()
            visual = f'<image x="60" y="220" width="1160" height="410" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{encoded}"/>'
        else:
            visual = '<text x="100" y="320" fill="#16324f" font-size="32">Brief → Schema check → Checklist → Human review</text><text x="100" y="410" fill="#16324f" font-size="24">5 buyer files · 10 written examples · 5 recovery scenarios</text><text x="100" y="470" fill="#16324f" font-size="24">No external AI service or automatic publishing included</text>'
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="769" viewBox="0 0 1280 769"><rect width="1280" height="769" fill="#edf3f5"/><rect width="1280" height="190" fill="#16324f"/><g font-family="Arial, sans-serif"><text x="60" y="85" fill="white" font-size="46">{html.escape(title)}</text><text x="60" y="140" fill="#bce4d7" font-size="28">{html.escape(subtitle)}</text>{visual}<text x="60" y="695" fill="#16324f" font-size="23">{len(files)} download files · Local review draft · Synthetic samples only</text><text x="60" y="735" fill="#16324f" font-size="20">Live Google Sheets / marketplace delivery not verified</text></g></svg>'
        (OUT / (folder + '-card.svg')).write_text(svg, encoding='utf-8')
        cards.append(f'<article><h2>{html.escape(title)}</h2><img alt="{html.escape(title)} sales card draft" src="{folder}-card.svg"><p>Included: {html.escape(", ".join(files))}</p></article>')
    (OUT / 'package-receipts.json').write_text(json.dumps(receipts, indent=2), encoding='utf-8')
    (OUT / 'sales-review.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Local sales review</title><style>body{font:18px Arial;max-width:1280px;margin:40px auto;background:#f5f7fa;color:#16324f}article{margin:40px 0}img{width:100%}p{line-height:1.6}</style><h1>Sales assets and package contents</h1><p>Review draft. No listing uploaded. Original preview pixels are embedded unchanged.</p>' + ''.join(cards) + '</html>', encoding='utf-8')
    print('PASS: 4 archives, exact manifests, CRC and source-byte equality; 4 native SVG cards at 1280 × 769')


if __name__ == '__main__':
    main()
