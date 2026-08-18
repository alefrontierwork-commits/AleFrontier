# ============================================================
# 예제 엑셀 생성 모듈
# 기능: 블로그 본문2의 예제 3종 → .xlsx 파일 자동 생성
# 구조: 시트1=예제1, 시트2=예제2, 시트3=예제3
#       각 시트 = 문제 상황 데이터 + 해결 후 데이터
# ============================================================

import json
import re
import subprocess
import sys
import os
import tempfile
from pathlib import Path

# Windows에서 서브프로세스 콘솔 창 숨기기
_CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
from openpyxl import Workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter

# ── 색상 상수 ─────────────────────────────────────────────
CLR_HEADER_PROB = "C00000"   # 문제 헤더 (진한 빨강)
CLR_HEADER_SOL  = "375623"   # 해결 헤더 (진한 초록)
CLR_PROB_BG     = "FCE4D6"   # 문제 데이터 배경 (연한 주황)
CLR_SOL_BG      = "E2EFDA"   # 해결 데이터 배경 (연한 초록)
CLR_TITLE_BG    = "2F4F8F"   # 시트 제목 배경 (남색)
CLR_TIP_BG      = "FFF2CC"   # 팁 배경 (연한 노랑)


# ══════════════════════════════════════════════════════════
# Claude 우선, 실패 시 Codex로 예제 데이터 추출
# ══════════════════════════════════════════════════════════

def _call_claude(prompt: str) -> str:
    clean_env = {k: v for k, v in os.environ.items()
                 if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN",
                               "CLAUDE_API_KEY", "ANTHROPIC_BASE_URL")}
    cmd_variants = [
        ["claude", "--print", "--dangerously-skip-permissions"],
        ["claude", "-p", "--dangerously-skip-permissions"],
        ["claude", "--print"],
        ["claude", "-p"],
    ]
    for cmd in cmd_variants:
        try:
            r = subprocess.run(
                cmd,
                input=prompt,
                capture_output=True, text=True,
                encoding="utf-8", timeout=120,
                env=clean_env,
                creationflags=_CREATE_NO_WINDOW,
            )
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.strip()
        except Exception:
            return ""
    return ""


def _call_codex(prompt: str) -> str:
    clean_env = os.environ.copy()
    output_path = Path(tempfile.gettempdir()) / f"example_codex_{os.getpid()}.txt"
    # 프롬프트를 stdin으로 전달하고 최종 응답만 파일로 받음
    cmd_variants = [
        ["codex.cmd", "exec", "--skip-git-repo-check", "--color", "never", "-o", str(output_path), "-"],
        ["codex", "exec", "--skip-git-repo-check", "--color", "never", "-o", str(output_path), "-"],
    ]
    try:
        for cmd in cmd_variants:
            output_path.write_text("", encoding="utf-8")
            r = subprocess.run(
                cmd,
                input=prompt,
                capture_output=True, text=True,
                encoding="utf-8", timeout=120,
                env=clean_env,
                creationflags=_CREATE_NO_WINDOW,
            )
            response = output_path.read_text(encoding="utf-8", errors="ignore").strip()
            if r.returncode == 0 and response:
                return response
    except Exception:
        return ""
    finally:
        try:
            output_path.unlink(missing_ok=True)
        except Exception:
            pass
    return ""


def _call_ai(prompt: str) -> str:
    return _call_claude(prompt) or _call_codex(prompt)


def extract_examples_as_json(content: str, category: str, topic: str) -> list[dict]:
    """
    블로그 본문에서 예제 3종을 추출하고,
    각 예제를 엑셀로 표현할 수 있는 JSON 구조로 반환.
    """
    # 본문2 섹션만 추출
    body2_match = re.search(
        r'(본문\s*2|##\s*본문2|예제\s*문제|실습)(.*?)(Q&A|결론|##\s*결론)',
        content, re.DOTALL | re.IGNORECASE
    )
    body2 = body2_match.group(2) if body2_match else content

    prompt = f"""아래 블로그 본문2(예제 섹션)를 분석해서, 예제 3종의 데이터를 JSON으로 만들어주세요.

카테고리: {category}
주제: {topic}

본문2 내용:
{body2[:3000]}

각 예제마다 아래 JSON 형식으로 만들어주세요.
엑셀 스프레드시트에 실제로 입력할 수 있는 현실적인 데이터여야 합니다.

출력 형식 (JSON 배열, 다른 설명 없이):
[
  {{
    "title": "예제 1 제목",
    "problem_desc": "어떤 오류/문제 상황인지 한 줄 설명",
    "problem_headers": ["열이름1", "열이름2", "열이름3"],
    "problem_data": [
      ["값1", "값2", "값3"],
      ["값1", "값2", "값3"],
      ["값1", "값2", "값3"]
    ],
    "solution_desc": "어떻게 해결했는지 한 줄 설명",
    "solution_headers": ["열이름1", "열이름2", "열이름3"],
    "solution_data": [
      ["값1", "값2", "값3"],
      ["값1", "값2", "값3"],
      ["값1", "값2", "값3"]
    ],
    "tip": "핵심 포인트 한 줄"
  }},
  {{ ... }},
  {{ ... }}
]

주의:
- 반드시 예제 3개
- 데이터는 실제처럼 구체적으로 (숫자, 이름, 날짜 등)
- JSON만 출력, 앞뒤 설명 없이
"""
    raw = _call_ai(prompt)
    if not raw:
        return []

    # JSON 파싱
    try:
        # 코드블록 제거
        raw = re.sub(r"```(?:json)?", "", raw).strip().rstrip("`").strip()
        data = json.loads(raw)
        if isinstance(data, list):
            return data[:3]
    except Exception:
        pass
    return []


# ══════════════════════════════════════════════════════════
# 스타일 헬퍼
# ══════════════════════════════════════════════════════════

def _cell_style(ws, row, col, value="", bold=False, bg=None, fg="000000",
                align="left", border=False, font_size=11):
    cell = ws.cell(row=row, column=col, value=value)
    cell.font = Font(bold=bold, color=fg, size=font_size, name="맑은 고딕")
    cell.alignment = Alignment(horizontal=align, vertical="center", wrap_text=True)
    if bg:
        cell.fill = PatternFill("solid", start_color=bg)
    if border:
        thin = Side(style="thin", color="AAAAAA")
        cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)
    return cell


def _write_section(ws, start_row, start_col, headers, rows, header_bg, data_bg, label):
    """헤더 + 데이터 행 작성"""
    col_count = len(headers)

    # 섹션 라벨 (병합)
    label_cell = ws.cell(row=start_row, column=start_col, value=label)
    label_cell.font = Font(bold=True, color="FFFFFF", size=11, name="맑은 고딕")
    label_cell.fill = PatternFill("solid", start_color=header_bg)
    label_cell.alignment = Alignment(horizontal="center", vertical="center")
    if col_count > 1:
        ws.merge_cells(
            start_row=start_row, start_column=start_col,
            end_row=start_row, end_column=start_col + col_count - 1
        )

    # 헤더
    for ci, h in enumerate(headers):
        _cell_style(ws, start_row + 1, start_col + ci, h,
                    bold=True, bg=header_bg, fg="FFFFFF", align="center", border=True)

    # 데이터
    for ri, row_data in enumerate(rows):
        for ci, val in enumerate(row_data):
            _cell_style(ws, start_row + 2 + ri, start_col + ci, val,
                        bg=data_bg, border=True, align="center")

    return start_row + 2 + len(rows)


# ══════════════════════════════════════════════════════════
# 엑셀 빌드
# ══════════════════════════════════════════════════════════

def build_example_xlsx(examples: list[dict], output_path: Path, topic: str) -> Path:
    """예제 3종 → xlsx 파일 생성"""
    wb = Workbook()
    wb.remove(wb.active)  # 기본 시트 제거

    sheet_names = ["예제1", "예제2", "예제3"]

    for idx, (ex, sname) in enumerate(zip(examples, sheet_names)):
        ws = wb.create_sheet(title=sname)
        ws.sheet_view.showGridLines = True
        ws.row_dimensions[1].height = 30
        ws.row_dimensions[2].height = 20

        # ── 시트 제목 ──────────────────────────────────
        title_val = f"{sname}. {ex.get('title', '')}"
        title_cell = ws.cell(row=1, column=1, value=title_val)
        title_cell.font = Font(bold=True, color="FFFFFF", size=14, name="맑은 고딕")
        title_cell.fill = PatternFill("solid", start_color=CLR_TITLE_BG)
        title_cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.merge_cells("A1:H1")

        # ── 문제 상황 섹션 ─────────────────────────────
        prob_headers = ex.get("problem_headers", [])
        prob_data    = ex.get("problem_data", [])
        prob_desc    = ex.get("problem_desc", "")

        # 설명 행
        desc_cell = ws.cell(row=3, column=1, value=f"❌ 문제 상황: {prob_desc}")
        desc_cell.font = Font(bold=True, color=CLR_HEADER_PROB, size=11, name="맑은 고딕")
        ws.merge_cells(f"A3:H3")

        end_row = _write_section(
            ws, start_row=4, start_col=1,
            headers=prob_headers, rows=prob_data,
            header_bg=CLR_HEADER_PROB, data_bg=CLR_PROB_BG,
            label="▼ 오류 재현 데이터"
        )

        # ── 해결 후 섹션 ───────────────────────────────
        sol_headers = ex.get("solution_headers", prob_headers)
        sol_data    = ex.get("solution_data", [])
        sol_desc    = ex.get("solution_desc", "")
        gap_row     = end_row + 1

        sol_desc_cell = ws.cell(row=gap_row, column=1,
                                value=f"✅ 해결 후: {sol_desc}")
        sol_desc_cell.font = Font(bold=True, color=CLR_HEADER_SOL, size=11, name="맑은 고딕")
        ws.merge_cells(f"A{gap_row}:H{gap_row}")

        end_row2 = _write_section(
            ws, start_row=gap_row + 1, start_col=1,
            headers=sol_headers, rows=sol_data,
            header_bg=CLR_HEADER_SOL, data_bg=CLR_SOL_BG,
            label="▼ 수정 완료 데이터"
        )

        # ── 팁 박스 ────────────────────────────────────
        tip_row = end_row2 + 2
        tip_cell = ws.cell(row=tip_row, column=1,
                           value=f"💡 핵심 포인트: {ex.get('tip', '')}")
        tip_cell.font = Font(bold=True, color="7B3F00", size=11, name="맑은 고딕")
        tip_cell.fill = PatternFill("solid", start_color=CLR_TIP_BG)
        tip_cell.alignment = Alignment(horizontal="left", vertical="center",
                                       wrap_text=True)
        ws.merge_cells(f"A{tip_row}:H{tip_row}")
        ws.row_dimensions[tip_row].height = 40

        # ── 열 너비 자동 설정 ──────────────────────────
        col_count = max(len(prob_headers), len(sol_headers), 1)
        for ci in range(1, col_count + 1):
            ws.column_dimensions[get_column_letter(ci)].width = 20

    wb.save(str(output_path))
    return output_path


# ══════════════════════════════════════════════════════════
# 통합 함수
# ══════════════════════════════════════════════════════════

def generate_example_file(
    content: str,
    category: str,
    topic: str,
    save_dir: Path,
    filename_stem: str,
) -> Path | None:
    """
    블로그 글에서 예제 추출 → Excel 저장.
    반환: 저장된 xlsx 경로 (실패 시 None)
    """
    examples = extract_examples_as_json(content, category, topic)
    if not examples:
        return None

    # 예제가 3개 미만이면 빈 템플릿으로 채우기
    while len(examples) < 3:
        examples.append({
            "title": f"예제 {len(examples)+1}",
            "problem_desc": "",
            "problem_headers": ["항목", "내용", "비고"],
            "problem_data": [["", "", ""]],
            "solution_desc": "",
            "solution_headers": ["항목", "내용", "비고"],
            "solution_data": [["", "", ""]],
            "tip": "",
        })

    xlsx_path = save_dir / f"{filename_stem}_예제.xlsx"
    build_example_xlsx(examples, xlsx_path, topic)
    return xlsx_path
