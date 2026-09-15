"""AleFrontier 한글 통합 관제실 GUI."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import threading
import tkinter as tk
import uuid
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog, ttk

from automation_control import get_state, set_state
from control_center_core import ControlCenterRepository
from control_center_services import analysis_to_work_draft, analyze_gmail_export, analyze_job_submission
from monitor_status import build_status
from review_pipeline import ReviewCase, Status, load_review_case, request_claude_review, request_claude_verification, request_codex_review, sanitize, save_phi_learning_case, save_review_case
from pc_sync import queue_paths
from orchestration import TEAMS
from orchestration_dashboard import dashboard_snapshot, register_contract


상태명 = {
    "DRAFT": "초안", "APPROVED": "승인", "PC_QUEUED": "PC 대기",
    "PC_PROCESSING": "PC 처리 중", "COMPLETED": "완료", "FAILED": "실패",
    "ON_HOLD": "보류", "PLANNED": "예정", "RECEIVED": "입금 완료",
    "CANCELLED": "취소", "NORMAL": "정상", "PAUSED": "일시 정지",
    "EMERGENCY_STOP": "긴급 중지", "RECOVERY_REQUIRED": "복구 확인 필요",
    "UNKNOWN": "확인 불가", "UNAVAILABLE": "사용 불가",
}
우선순위명 = {"LOW": "낮음", "MEDIUM": "보통", "HIGH": "높음"}
관계명 = {"NEW": "신규", "ONGOING": "진행 중", "REPEAT": "재계약", "INACTIVE": "휴면"}
업무유형명 = {
    "AUTOMATION_DEVELOPMENT": "자동화 개발", "AI_ANALYSIS": "인공지능 분석",
    "MAINTENANCE": "유지보수", "CONSULTING": "기술 자문", "OTHER": "기타",
}
상태코드 = {값: 키 for 키, 값 in 상태명.items()}
우선순위코드 = {값: 키 for 키, 값 in 우선순위명.items()}
관계코드 = {값: 키 for 키, 값 in 관계명.items()}
업무유형코드 = {값: 키 for 키, 값 in 업무유형명.items()}
검수상태명 = {
    "PHI_ANALYZED": "Phi 분석 완료", "CODEX_REVIEWED": "Codex 검수 완료",
    "RESULTS_INTEGRATED": "결과 통합 완료", "CLAUDE_REVIEWED": "Claude 검수 완료",
    "USER_APPROVED": "사용자 승인 완료", "CLAUDE_VERIFIED": "최종 검증 완료",
    "SANITIZED": "민감 정보 제거 완료", "PHI_LEARNING_READY": "Phi 학습 준비 완료",
    "NEEDS_REVISION": "수정 필요", "CODEX_BLOCKED": "Codex 검수 차단",
}
결과항목명 = {
    "status": "상태", "analysis": "분석", "score": "점수", "recommendation": "추천",
    "reasons": "추천 근거", "risks": "위험", "next_action": "다음 행동",
    "difficulty": "난이도", "required_skills": "필요 기술", "hidden_risks": "숨은 위험",
    "summary": "요약", "stage": "업무 단계", "urgency": "긴급도", "confidence": "신뢰도",
    "risk_level": "위험 수준", "clarification_questions": "확인 질문",
    "attachment_review_required": "첨부파일 사람 검토 필요", "title": "제목",
}

배경색 = "#FFF8F3"
사이드색 = "#5B4B8A"
사이드선택색 = "#FF7D9C"
사이드호버색 = "#7162A0"
본문색 = "#3D315B"
보조색 = "#7D728A"
버튼활성색 = "#F9C7DA"
카드색 = "#FFFEFC"
테두리색 = "#E9DFF2"
연한분홍색 = "#FFF0F5"
연한보라색 = "#F3EEFF"
카드강조색 = ("#FF8FAB", "#8CC9B5", "#F3B56B", "#9B8BD7")
카드아이콘 = ("♡", "♧", "₩", "✦")
페이지정보 = {
    "통합 도구": ("AleFrontier Studio", "데이터 정제, 연속 작업, 블로그 검토와 작업 이력을 관리합니다.", ""),
    "홈": ("나의 작업 공간", "오늘 할 일을 가볍게 둘러보세요.", "⌂"),
    "분석함": ("분석함", "외주 일감과 메일 문의를 차분히 살펴봐요.", "◇"),
    "검수": ("검수 정원", "결과를 한 단계씩 안전하게 다듬어요.", "✓"),
    "업무": ("업무 보관함", "해야 할 일과 진행 상태를 한곳에서 관리해요.", "▤"),
    "고객": ("고객 수첩", "소중한 고객과의 관계를 기록해요.", "♧"),
    "수금": ("수금 장부", "예정 금액과 입금 내역을 꼼꼼히 확인해요.", "₩"),
    "시스템": ("안전 설정", "자동화 상태와 자료 보관을 관리해요.", "⚙"),
    "블로그": ("블로그 생성", "블로그 원고를 자동으로 만들어요.", "✎"),
    "Harness": ("Harness 관제", "AI 작업 규칙과 검증 결과를 한 화면에서 확인해요.", "◈"),
    "팀 자동화": ("팀 자동화", "PC의 일곱 팀 작업 장부를 확인하고 승인된 내부 계약을 등록합니다.", "◉"),
}


def blog_generator_app_dir() -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / "blog_generator_app"


def 금액표시(value) -> str:
    return "-" if value in (None, "") else f"{int(value):,}원"


def 날짜표시(value) -> str:
    if not value:
        return "-"
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d %H:%M")
    except (ValueError, TypeError):
        return str(value)


def harness_workspace_root() -> Path:
    """Find the workspace for source runs and the packaged Control Center."""
    source_root = Path(__file__).resolve().parent.parent
    executable = Path(sys.executable).resolve()
    candidates = [source_root]
    if getattr(sys, "frozen", False):
        candidates.extend(executable.parent.parents)
    for candidate in candidates:
        if (candidate / "scripts" / "harness_check.ps1").is_file():
            return candidate
    return source_root


def harness_command(full_verification: bool) -> list[str]:
    script = "verify.ps1" if full_verification else "harness_check.ps1"
    return ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(harness_workspace_root() / "scripts" / script)]


def parse_verification_output(output: str, return_code: int) -> dict:
    """Convert safe, local verification console output into a display summary."""
    match = re.search(r"(\d+) passed(?:, (\d+) skipped)?", output)
    return {
        "passed": return_code == 0 and "Harness check passed:" in output,
        "tests_passed": int(match.group(1)) if match else None,
        "tests_skipped": int(match.group(2) or 0) if match else None,
        "output": output.strip(),
    }


def 정수변환(value: str, field: str, *, allow_empty: bool = True) -> int | None:
    cleaned = value.replace(",", "").replace("원", "").strip()
    if not cleaned and allow_empty:
        return None
    try:
        number = int(cleaned)
    except ValueError as exc:
        raise ValueError(f"{field}은(는) 숫자로 입력하세요.") from exc
    if number < 0:
        raise ValueError(f"{field}은(는) 0보다 작을 수 없습니다.")
    return number


def 한글결과(value):
    if isinstance(value, dict):
        return {결과항목명.get(key, key): 한글결과(item) for key, item in value.items() if key not in {"source", "mail", "description"}}
    if isinstance(value, list):
        return [한글결과(item) for item in value]
    return value


class 입력창(tk.Toplevel):
    def __init__(self, parent, title: str, width: int = 520, height: int = 500):
        super().__init__(parent)
        self.title(title)
        self.geometry(f"{width}x{height}")
        self.resizable(False, False)
        self.configure(bg=배경색)
        self.transient(parent)
        self.grab_set()
        self.result = None
        self.body = ttk.Frame(self, padding=24)
        self.body.pack(fill="both", expand=True)
        self.body.columnconfigure(1, weight=1)
        self.protocol("WM_DELETE_WINDOW", self.destroy)

    def field(self, row: int, label: str, variable, values=None):
        ttk.Label(self.body, text=label).grid(row=row, column=0, sticky="w", padx=(0, 14), pady=7)
        if values:
            widget = ttk.Combobox(self.body, textvariable=variable, values=values, state="readonly")
        else:
            widget = ttk.Entry(self.body, textvariable=variable)
        widget.grid(row=row, column=1, sticky="ew", pady=7)
        return widget

    def buttons(self, row: int, save_command):
        box = ttk.Frame(self.body)
        box.grid(row=row, column=0, columnspan=2, sticky="e", pady=(20, 0))
        ttk.Button(box, text="취소", command=self.destroy).pack(side="left", padx=4)
        ttk.Button(box, text="저장", style="강조.TButton", command=save_command).pack(side="left", padx=4)


class 고객입력창(입력창):
    def __init__(self, parent, customer=None):
        super().__init__(parent, "고객 수정" if customer else "새 고객", height=250)
        self.customer = customer
        self.name = tk.StringVar(value=(customer or {}).get("name", ""))
        self.relationship = tk.StringVar(value=관계명.get((customer or {}).get("relationship", "NEW"), "신규"))
        first = self.field(0, "고객명", self.name)
        self.field(1, "관계", self.relationship, list(관계명.values()))
        self.buttons(2, self.save)
        first.focus_set()

    def save(self):
        if not self.name.get().strip():
            return messagebox.showwarning("입력 확인", "고객명을 입력하세요.", parent=self)
        self.result = {"name": self.name.get().strip(), "relationship": 관계코드[self.relationship.get()]}
        self.destroy()


class 업무입력창(입력창):
    def __init__(self, parent, customers, work=None):
        super().__init__(parent, "업무 수정" if work else "새 업무", height=590)
        self.work = work
        self.customers = customers
        self.customer_by_label = {f"{item['name']}  ·  {item['id']}": item["id"] for item in customers}
        selected_customer = next((label for label, cid in self.customer_by_label.items() if cid == (work or {}).get("customer_id")), "")
        self.title_var = tk.StringVar(value=(work or {}).get("title", ""))
        self.customer = tk.StringVar(value=selected_customer or (next(iter(self.customer_by_label), "")))
        self.work_type = tk.StringVar(value=업무유형명.get((work or {}).get("work_type", "AUTOMATION_DEVELOPMENT"), "자동화 개발"))
        self.priority = tk.StringVar(value=우선순위명.get((work or {}).get("priority", "MEDIUM"), "보통"))
        self.due_date = tk.StringVar(value=(work or {}).get("due_date") or "")
        self.amount = tk.StringVar(value="" if (work or {}).get("expected_amount") is None else str(work["expected_amount"]))
        first = self.field(0, "업무 제목", self.title_var)
        customer_widget = self.field(1, "고객", self.customer, list(self.customer_by_label))
        if work:
            customer_widget.configure(state="disabled")
        self.field(2, "업무 유형", self.work_type, list(업무유형명.values()))
        self.field(3, "우선순위", self.priority, list(우선순위명.values()))
        self.field(4, "마감일", self.due_date)
        self.field(5, "예상 금액", self.amount)
        ttk.Label(self.body, text="설명").grid(row=6, column=0, sticky="nw", padx=(0, 14), pady=7)
        self.description = tk.Text(self.body, height=8, wrap="word", relief="solid", borderwidth=1)
        self.description.grid(row=6, column=1, sticky="ew", pady=7)
        self.description.insert("1.0", (work or {}).get("description", ""))
        self.buttons(7, self.save)
        first.focus_set()

    def save(self):
        try:
            if not self.title_var.get().strip():
                raise ValueError("업무 제목을 입력하세요.")
            if not self.customer.get():
                raise ValueError("먼저 고객을 등록하세요.")
            self.result = {
                "title": self.title_var.get().strip(),
                "customer_id": self.customer_by_label[self.customer.get()],
                "work_type": 업무유형코드[self.work_type.get()],
                "priority": 우선순위코드[self.priority.get()],
                "description": self.description.get("1.0", "end-1c").strip(),
                "due_date": self.due_date.get().strip() or None,
                "expected_amount": 정수변환(self.amount.get(), "예상 금액"),
            }
            self.destroy()
        except (ValueError, KeyError) as exc:
            messagebox.showwarning("입력 확인", str(exc), parent=self)


class 수금입력창(입력창):
    def __init__(self, parent, works):
        super().__init__(parent, "수금 내역 추가", height=340)
        self.work_by_label = {f"{item['title']}  ·  {item['id']}": item["id"] for item in works}
        self.work = tk.StringVar(value=next(iter(self.work_by_label), ""))
        self.amount = tk.StringVar()
        self.status = tk.StringVar(value="예정")
        self.planned = tk.StringVar()
        self.paid = tk.StringVar()
        self.field(0, "업무", self.work, list(self.work_by_label))
        first = self.field(1, "금액", self.amount)
        self.field(2, "상태", self.status, ["예정", "입금 완료", "취소"])
        self.field(3, "예정일", self.planned)
        self.field(4, "입금일", self.paid)
        self.buttons(5, self.save)
        first.focus_set()

    def save(self):
        try:
            amount = 정수변환(self.amount.get(), "금액", allow_empty=False)
            if not amount:
                raise ValueError("금액은 0보다 커야 합니다.")
            if not self.work.get():
                raise ValueError("먼저 업무를 등록하세요.")
            self.result = {
                "work_id": self.work_by_label[self.work.get()], "amount": amount,
                "status": 상태코드[self.status.get()], "planned_date": self.planned.get().strip() or None,
                "paid_date": self.paid.get().strip() or None,
            }
            self.destroy()
        except (ValueError, KeyError) as exc:
            messagebox.showwarning("입력 확인", str(exc), parent=self)


class 자동화작업입력창(입력창):
    """Collect a contract reference only; execution stays outside this dialog."""
    def __init__(self, parent):
        super().__init__(parent, "내부 작업 계약 등록", height=390)
        self.key = tk.StringVar()
        self.workflow = tk.StringVar(value="rnd")
        self.source = tk.StringVar()
        self.authority = tk.StringVar()
        self.priority = tk.StringVar(value="50")
        first = self.field(0, "작업 ID", self.key)
        self.field(1, "담당 workflow", self.workflow, sorted(workflow for team in TEAMS.values() for workflow in team["workflows"]))
        self.field(2, "입력 근거 경로", self.source)
        self.field(3, "승인 근거 경로", self.authority)
        self.field(4, "우선순위 (0~100)", self.priority)
        tk.Label(self.body, text="등록 후에도 작업은 PENDING입니다. 실행·외부 전달은 시작하지 않습니다.", bg=배경색, fg=보조색, font=("맑은 고딕", 8), anchor="w", justify="left", wraplength=420).grid(row=5, column=0, columnspan=2, sticky="w", pady=(8, 0))
        self.buttons(6, self.save)
        first.focus_set()

    def save(self):
        try:
            priority = int(self.priority.get().strip())
            if not self.key.get().strip() or not self.source.get().strip() or not self.authority.get().strip():
                raise ValueError("작업 ID, 입력 근거와 승인 근거를 모두 입력하세요.")
            if not 0 <= priority <= 100:
                raise ValueError("우선순위는 0~100 사이여야 합니다.")
            self.result = {
                "key": self.key.get().strip(), "workflow": self.workflow.get(),
                "source": self.source.get().strip(), "authority": self.authority.get().strip(),
                "priority": priority,
            }
            self.destroy()
        except ValueError as exc:
            messagebox.showwarning("입력 확인", str(exc), parent=self)


class 관제실(tk.Tk):
    def __init__(self, repository=None):
        super().__init__()
        self.repo = repository or ControlCenterRepository()
        self.settings = self.repo.read_settings()
        self.title("AleFrontier · 통합 관제실")
        self.geometry("1280x780")
        self.minsize(1020, 650)
        self.configure(bg=배경색)
        self.current_page = "홈"
        self.latest_analysis = None
        self.review_case = None
        self.review_file = self.repo.root / "review_cases.json"
        self.learning_file = self.repo.root / "phi_learning.jsonl"
        self.nav_buttons = {}
        self._sync_job = None
        self._queue_watch_job = None
        self._queue_signature = None
        self._is_syncing = False
        self._sync_queue_root = tk.StringVar()
        self._style()
        self._layout()
        self.show_page("홈")
        self._start_auto_sync()
        self._start_queue_watch()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _on_close(self):
        if hasattr(self, "studio") and not self.studio.can_close():
            return
        if self._sync_job:
            self.after_cancel(self._sync_job)
            self._sync_job = None
        if self._queue_watch_job:
            self.after_cancel(self._queue_watch_job)
            self._queue_watch_job = None
        self.destroy()

    def _style(self):
        style = ttk.Style(self)
        if "clam" in style.theme_names():
            style.theme_use("clam")
        style.configure("TFrame", background=배경색)
        style.configure("TLabel", background=배경색, foreground=본문색, font=("맑은 고딕", 10))
        style.configure("TButton", font=("맑은 고딕", 10), padding=(13, 8), background=연한보라색, foreground=본문색, borderwidth=0, relief="flat")
        style.map("TButton", background=[("active", "#E8DFFF"), ("pressed", "#DDD1FA")])
        style.configure("강조.TButton", foreground="#FFFFFF", background=사이드선택색, font=("맑은 고딕", 10, "bold"), padding=(15, 8), borderwidth=0)
        style.map("강조.TButton", background=[("active", "#FF678C"), ("pressed", "#ED597E")], foreground=[("disabled", "#F8DCE4")])
        style.configure("동그란.TButton", foreground=본문색, background=버튼활성색, font=("맑은 고딕", 9, "bold"), padding=(12, 6), borderwidth=0, relief="flat")
        style.map("동그란.TButton", background=[("active", "#F7B9D0"), ("pressed", "#F3A3C8")], foreground=[("disabled", "#B08AA0")])
        style.configure("TEntry", padding=7, fieldbackground="#FFFFFF", bordercolor=테두리색, lightcolor=테두리색, darkcolor=테두리색)
        style.configure("TCombobox", padding=6, fieldbackground="#FFFFFF", bordercolor=테두리색, arrowcolor=사이드선택색)
        style.configure("Treeview", font=("맑은 고딕", 10), rowheight=34, fieldbackground=카드색, background=카드색, foreground=본문색, borderwidth=0)
        style.map("Treeview", background=[("selected", "#FFE2EB")], foreground=[("selected", 본문색)])
        style.configure("Treeview.Heading", font=("맑은 고딕", 10, "bold"), padding=9, background=연한보라색, foreground=본문색, relief="flat")
        style.map("Treeview.Heading", background=[("active", "#E9E0FF")])
        style.configure("TNotebook", background=배경색, borderwidth=0, tabmargins=(0, 0, 0, 8))
        style.configure("TNotebook.Tab", font=("맑은 고딕", 10, "bold"), padding=(18, 10), background="#EDE6F8", foreground=보조색, borderwidth=0)
        style.map("TNotebook.Tab", background=[("selected", 카드색), ("active", "#F8E8EF")], foreground=[("selected", 사이드선택색)])

    def _layout(self):
        sidebar = tk.Frame(self, bg=사이드색, width=242)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        brand = tk.Frame(sidebar, bg=사이드색)
        brand.pack(fill="x", padx=18, pady=(23, 20))
        logo = tk.Canvas(brand, width=44, height=44, bg=사이드색, highlightthickness=0)
        logo.pack(side="left")
        logo.create_oval(3, 3, 41, 41, fill="#FFD2DF", outline="")
        logo.create_text(22, 22, text="A", fill=사이드색, font=("맑은 고딕", 16, "bold"))
        brand_text = tk.Frame(brand, bg=사이드색)
        brand_text.pack(side="left", padx=(10, 0))
        tk.Label(brand_text, text="AleFrontier", bg=사이드색, fg="white", font=("맑은 고딕", 16, "bold"), anchor="w").pack(fill="x")
        tk.Label(brand_text, text="나만의 작은 관제실  ✦", bg=사이드색, fg="#E1D9F4", font=("맑은 고딕", 8), anchor="w").pack(fill="x")
        tk.Label(sidebar, text="  둘러보기", bg=사이드색, fg="#D9D0EF", font=("맑은 고딕", 9, "bold"), anchor="w").pack(fill="x", padx=18, pady=(0, 8))
        for name, icon in (("홈", "⌂"), ("통합 도구", ""), ("Harness", "◈"), ("팀 자동화", "◉"), ("분석함", "◇"), ("검수", "✓"), ("업무", "▤"), ("고객", "♧"), ("수금", "₩"), ("블로그", "✎"), ("시스템", "⚙")):
            button = tk.Button(sidebar, text=f"  {icon}    {name}", command=lambda n=name: self.show_page(n), bg=사이드색, fg="#FFFFFF", activebackground=사이드선택색, activeforeground="#FFFFFF", bd=0, anchor="w", font=("맑은 고딕", 10, "bold"), padx=18, pady=10, cursor="hand2", relief="flat")
            button.pack(fill="x", padx=11, pady=3)
            button.bind("<Enter>", lambda _event, b=button, n=name: b.configure(bg=사이드호버색) if self.current_page != n else None)
            button.bind("<Leave>", lambda _event, b=button, n=name: b.configure(bg=사이드선택색 if self.current_page == n else 사이드색))
            self.nav_buttons[name] = button
        safe = tk.Frame(sidebar, bg="#4F417B", highlightthickness=1, highlightbackground="#7466A0")
        safe.pack(side="bottom", fill="x", padx=14, pady=16)
        tk.Label(safe, text="♡  안전한 로컬 보관", bg="#4F417B", fg="#FFD8E3", font=("맑은 고딕", 9, "bold"), anchor="w").pack(fill="x", padx=12, pady=(10, 2))
        tk.Label(safe, text="자료는 내 컴퓨터에만 저장돼요.", bg="#4F417B", fg="#D9D0EF", font=("맑은 고딕", 8), anchor="w").pack(fill="x", padx=12, pady=(0, 10))

        shell = tk.Frame(self, bg=배경색)
        shell.pack(side="left", fill="both", expand=True)
        top = tk.Frame(shell, bg=카드색, height=78, highlightthickness=1, highlightbackground=테두리색)
        top.pack(fill="x")
        top.pack_propagate(False)
        heading_area = tk.Frame(top, bg=카드색)
        heading_area.pack(side="left", padx=28, pady=12)
        self.heading = tk.Label(heading_area, text="", bg=카드색, fg=본문색, font=("맑은 고딕", 16, "bold"), anchor="w")
        self.heading.pack(fill="x")
        self.heading_hint = tk.Label(heading_area, text="", bg=카드색, fg=보조색, font=("맑은 고딕", 8), anchor="w")
        self.heading_hint.pack(fill="x", pady=(2, 0))
        top_right = tk.Frame(top, bg=카드색)
        top_right.pack(side="right", padx=18, pady=16, fill="y")
        self.queue_watch_state = tk.StringVar(value="동기화 감시: 대기")
        tk.Label(top_right, textvariable=self.queue_watch_state, bg="#FFF4D7", fg=본문색, font=("맑은 고딕", 8), anchor="w").pack(anchor="e")
        ttk.Button(top_right, text="↻  새로고침", style="동그란.TButton", command=self.refresh).pack(side="right", pady=(6, 0))
        self.content = tk.Frame(shell, bg=배경색)
        self.content.pack(fill="both", expand=True, padx=26, pady=20)
        self.status_text = tk.StringVar(value="준비됨")
        tk.Label(shell, textvariable=self.status_text, bg="#F0EAF8", fg=보조색, font=("맑은 고딕", 9), anchor="w", padx=16, pady=6).pack(fill="x", side="bottom")

    def _resolved_settings(self) -> dict:
        self.settings = self.repo.read_settings()
        return self.settings

    def _resolved_queue_root(self):
        return self.repo.resolve_queue_root()

    def _start_auto_sync(self):
        if self._sync_job:
            self.after_cancel(self._sync_job)
            self._sync_job = None
        settings = self._resolved_settings()
        if not settings.auto_sync_enabled:
            self.queue_watch_state.set("동기화 감시: 중지됨")
            return
        minutes = max(1, int(settings.auto_sync_minutes or 0))
        self._sync_job = self.after(minutes * 60_000, self._run_auto_sync)

    def _read_queue_signature(self, queue_root: Path) -> tuple[tuple[int, int], ...]:
        paths = queue_paths(str(queue_root))
        signature = []
        for key in ("requests", "processing", "results", "failed", "recovery", "quarantine"):
            files = list(paths[key].glob("*.json"))
            latest = int(max((entry.stat().st_mtime for entry in files), default=0))
            signature.append((len(files), latest))
        return tuple(signature)

    def _run_pc_sync(self, label: str = "실시간 동기화", keep_timer: bool = True):
        if self._is_syncing:
            self.queue_watch_state.set("동기화 감시: 처리 대기")
            if keep_timer:
                self._start_auto_sync()
                self._start_queue_watch()
            return

        queue_root = self._resolved_queue_root()
        self._is_syncing = True
        self.queue_watch_state.set(f"{label}: 처리 중")

        def done(result):
            self._is_syncing = False
            if result.get("updated") and result["updated"] > 0:
                self.refresh()
                self.status_text.set(f"{label}: PC 결과 {result['updated']}건 반영")
            else:
                self.status_text.set(f"{label}: 반영할 새 결과 없음")
            self.queue_watch_state.set("동기화 감시: 정상")
            if keep_timer:
                self._start_auto_sync()
            self._start_queue_watch()

        self._background(label, lambda: self.repo.sync_pc_results(str(queue_root)), done)

    def _poll_queue_watch(self):
        settings = self._resolved_settings()
        if not settings.auto_sync_enabled:
            self.queue_watch_state.set("동기화 감시: 중지됨")
            self._queue_watch_job = None
            return
        try:
            signature = self._read_queue_signature(self._resolved_queue_root())
            if self._queue_signature is not None and signature != self._queue_signature:
                self._run_pc_sync("큐 즉시 동기화", keep_timer=True)
            self._queue_signature = signature
            if self._is_syncing:
                self.queue_watch_state.set("동기화 감시: 처리 중")
            else:
                self.queue_watch_state.set("동기화 감시: 정상")
        except Exception as exc:
            self.queue_watch_state.set("동기화 감시: 경고")
            self.error(exc, "동기화 감시 실패")
        self._queue_watch_job = self.after(8_000, self._poll_queue_watch)

    def _start_queue_watch(self):
        if self._queue_watch_job:
            self.after_cancel(self._queue_watch_job)
            self._queue_watch_job = None
        settings = self._resolved_settings()
        if not settings.auto_sync_enabled:
            self.queue_watch_state.set("동기화 감시: 중지됨")
            return
        self.queue_watch_state.set("동기화 감시: 시작")
        self._queue_watch_job = self.after(2_000, self._poll_queue_watch)

    def _run_auto_sync(self):
        self._sync_job = None
        self._run_pc_sync("실시간 동기화", keep_timer=True)

    def _apply_system_settings(self):
        settings = self._resolved_settings()
        self._sync_queue_root.set(str(settings.queue_root or self._resolved_queue_root()))

    def show_page(self, name: str):
        self.current_page = name
        title, hint, icon = 페이지정보[name]
        self.heading.configure(text=f"{icon}  {title}")
        self.heading_hint.configure(text=hint)
        for key, button in self.nav_buttons.items():
            button.configure(bg=사이드선택색 if key == name else 사이드색)
        for child in self.content.winfo_children():
            if child is getattr(self, "studio", None):
                child.pack_forget()
                continue
            child.destroy()
        {"홈": self.home, "통합 도구": self.studio_page, "Harness": self.harness, "팀 자동화": self.team_automation, "분석함": self.analysis_box, "검수": self.review, "업무": self.works, "고객": self.customers, "수금": self.payments, "블로그": self.blog_page, "시스템": self.system}[name]()

    def refresh(self):
        self.show_page(self.current_page)
        self.status_text.set(f"{datetime.now().strftime('%H:%M:%S')}에 새로고침했습니다.")

    def _card(self, parent, title: str, value: str, hint: str, column: int):
        accent = 카드강조색[column % len(카드강조색)]
        card = tk.Frame(parent, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        card.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 8, 0), pady=(0, 18))
        tk.Frame(card, bg=accent, height=5).pack(fill="x")
        tk.Label(card, text=f"{카드아이콘[column]}  {title}", bg=카드색, fg=accent, font=("맑은 고딕", 9, "bold"), anchor="w").pack(fill="x", padx=18, pady=(12, 2))
        tk.Label(card, text=value, bg=카드색, fg=본문색, font=("맑은 고딕", 20, "bold"), anchor="w").pack(fill="x", padx=18)
        tk.Label(card, text=hint, bg=카드색, fg=보조색, font=("맑은 고딕", 8), anchor="w").pack(fill="x", padx=18, pady=(2, 14))

    def home(self):
        customers = self.repo.list_items("customers")
        works = self.repo.list_items("work_items")
        payments = self.repo.list_items("payments")
        received = sum(item["amount"] for item in payments if item["status"] == "RECEIVED")
        active = sum(item["status"] not in {"COMPLETED", "FAILED"} for item in works)
        hero = tk.Frame(self.content, bg=연한분홍색, highlightthickness=1, highlightbackground="#FFD5E1", height=104)
        hero.pack(fill="x", pady=(0, 16))
        hero.pack_propagate(False)
        hero_text = tk.Frame(hero, bg=연한분홍색)
        hero_text.pack(side="left", fill="both", expand=True, padx=22, pady=15)
        tk.Label(hero_text, text="오늘도 반가워요!  ♡", bg=연한분홍색, fg="#C94F75", font=("맑은 고딕", 15, "bold"), anchor="w").pack(fill="x")
        tk.Label(hero_text, text="작은 일부터 하나씩 체크하면 어느새 멋진 하루가 완성돼요.", bg=연한분홍색, fg=보조색, font=("맑은 고딕", 9), anchor="w").pack(fill="x", pady=(5, 0))
        doodle = tk.Canvas(hero, width=175, height=102, bg=연한분홍색, highlightthickness=0)
        doodle.pack(side="right", padx=(0, 16))
        doodle.create_oval(88, 16, 151, 79, fill="#FFD09E", outline="")
        doodle.create_oval(107, 31, 132, 56, fill="#FFF8F3", outline="")
        doodle.create_oval(55, 49, 92, 86, fill="#BCE3D5", outline="")
        doodle.create_text(34, 26, text="✦", fill="#A18AD5", font=("맑은 고딕", 15, "bold"))
        doodle.create_text(158, 16, text="♡", fill="#FF7D9C", font=("맑은 고딕", 12, "bold"))
        doodle.create_text(68, 68, text="A", fill="#5B4B8A", font=("맑은 고딕", 12, "bold"))
        cards = tk.Frame(self.content, bg=배경색)
        cards.pack(fill="x")
        for col in range(4):
            cards.columnconfigure(col, weight=1)
        self._card(cards, "진행 업무", f"{active}건", f"전체 {len(works)}건", 0)
        self._card(cards, "등록 고객", f"{len(customers)}명", "관계 정보를 한곳에서 관리", 1)
        self._card(cards, "입금 합계", 금액표시(received), "입금 완료 내역 기준", 2)
        try:
            automation_label = 상태명.get(get_state().get("state"), "확인 불가")
        except Exception:
            automation_label = "확인 불가"
        self._card(cards, "자동화", automation_label, "현재 안전 제어 상태", 3)
        section = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        section.pack(fill="both", expand=True)
        header = tk.Frame(section, bg=카드색)
        header.pack(fill="x", padx=20, pady=(16, 8))
        tk.Label(header, text="✿  최근 업무", bg=카드색, fg=본문색, font=("맑은 고딕", 13, "bold")).pack(side="left")
        ttk.Button(header, text="전체 보기  →", command=lambda: self.show_page("업무")).pack(side="right")
        table = self._tree(section, (("title", "업무", 300), ("status", "상태", 120), ("priority", "우선순위", 100), ("due", "마감일", 130)))
        for item in sorted(works, key=lambda x: x.get("updated_at", ""), reverse=True)[:10]:
            table.insert("", "end", values=(item["title"], 상태명.get(item["status"], item["status"]), 우선순위명.get(item["priority"], item["priority"]), item.get("due_date") or "-"))
        if not works:
            table.insert("", "end", values=("아직 등록된 업무가 없어요  ♡", "-", "-", "-"))

    def harness(self):
        workspace = harness_workspace_root()
        hero = tk.Frame(self.content, bg=연한보라색, highlightthickness=1, highlightbackground="#DDD1FA")
        hero.pack(fill="x", pady=(0, 16))
        tk.Label(hero, text="◈  AI 작업 환경 검증", bg=연한보라색, fg=사이드색, font=("맑은 고딕", 15, "bold"), anchor="w").pack(fill="x", padx=22, pady=(18, 3))
        tk.Label(hero, text="작업 규칙 → 테스트 → 사람 승인 순서를 지키는지 먼저 확인합니다. 검증은 로컬에서만 실행되며 외부 작업을 수행하지 않습니다.", bg=연한보라색, fg=보조색, font=("맑은 고딕", 9), anchor="w", justify="left", wraplength=820).pack(fill="x", padx=22, pady=(0, 14))

        cards = tk.Frame(self.content, bg=배경색)
        cards.pack(fill="x")
        for col in range(3):
            cards.columnconfigure(col, weight=1)
        self._card(cards, "1. Harness 계약", "먼저 확인", "문서·규칙·명세 연결", 0)
        self._card(cards, "2. 전체 테스트", "그다음 실행", "Python 회귀 테스트", 1)
        self._card(cards, "3. 외부 실행", "사람 승인", "자동 실행하지 않음", 2)

        actions = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        actions.pack(fill="x", pady=(0, 16))
        tk.Label(actions, text="검증 실행", bg=카드색, fg=본문색, font=("맑은 고딕", 13, "bold"), anchor="w").pack(fill="x", padx=20, pady=(16, 4))
        tk.Label(actions, text=f"저장소: {workspace}", bg=카드색, fg=보조색, font=("맑은 고딕", 8), anchor="w").pack(fill="x", padx=20, pady=(0, 10))
        buttons = tk.Frame(actions, bg=카드색)
        buttons.pack(fill="x", padx=16, pady=(0, 16))
        ttk.Button(buttons, text="Harness Check 실행", command=self.run_harness_check).pack(side="left", padx=4)
        ttk.Button(buttons, text="전체 검증 실행", style="강조.TButton", command=self.run_full_verification).pack(side="left", padx=4)
        ttk.Button(buttons, text="로드맵 열기", command=self.show_harness_roadmap).pack(side="left", padx=4)

        result = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        result.pack(fill="both", expand=True)
        tk.Label(result, text="최근 검증 결과", bg=카드색, fg=본문색, font=("맑은 고딕", 13, "bold"), anchor="w").pack(fill="x", padx=20, pady=(16, 2))
        tk.Label(result, text="명령 출력에는 고객 데이터나 비밀값을 표시하지 않습니다.", bg=카드색, fg=보조색, font=("맑은 고딕", 8), anchor="w").pack(fill="x", padx=20)
        self.harness_result_box = self._result_box(result)
        self._show_result(self.harness_result_box, {"status": "READY", "next_step": "Harness Check 또는 전체 검증 실행", "roadmap": "docs/harness-roadmap.md"})

    def _run_harness_command(self, full_verification: bool):
        label = "전체 검증" if full_verification else "Harness Check"

        def operation():
            completed = subprocess.run(
                harness_command(full_verification), cwd=harness_workspace_root(), capture_output=True,
                text=True, encoding="utf-8", errors="replace", timeout=300,
            )
            output = "\n".join(part for part in (completed.stdout, completed.stderr) if part)
            return {"command": " ".join(harness_command(full_verification)), "return_code": completed.returncode, **parse_verification_output(output, completed.returncode)}

        def complete(result):
            if hasattr(self, "harness_result_box") and self.harness_result_box.winfo_exists():
                self._show_result(self.harness_result_box, result)
            self.status_text.set(f"{label}: {'통과' if result['passed'] else '실패'}")

        self._background(label, operation, complete)

    def run_harness_check(self):
        self._run_harness_command(False)

    def run_full_verification(self):
        self._run_harness_command(True)

    def show_harness_roadmap(self):
        path = harness_workspace_root() / "docs" / "harness-roadmap.md"
        try:
            content = path.read_text(encoding="utf-8")
        except OSError as exc:
            return self.error(exc, "로드맵 열기 실패")
        dialog = 입력창(self, "Harness 검증 로드맵", width=780, height=620)
        dialog.body.destroy()
        text = tk.Text(dialog, wrap="word", relief="flat", font=("맑은 고딕", 10), bg="#FFFCFD", fg=본문색, padx=20, pady=16)
        text.pack(fill="both", expand=True)
        text.insert("1.0", content)
        text.configure(state="disabled")

    def team_automation(self):
        ledger_root = harness_workspace_root() / ".orchestration"
        snapshot = dashboard_snapshot(ledger_root)
        hero = tk.Frame(self.content, bg=연한보라색, highlightthickness=1, highlightbackground="#DDD1FA")
        hero.pack(fill="x", pady=(0, 16))
        tk.Label(hero, text="◉  PC 공통 작업 장부", bg=연한보라색, fg=사이드색, font=("맑은 고딕", 15, "bold"), anchor="w").pack(fill="x", padx=22, pady=(18, 3))
        tk.Label(hero, text="PC에서 실행되는 같은 장부를 확인합니다. 계약 등록은 PENDING 상태만 만들며 실행·외부 전달을 시작하지 않습니다.", bg=연한보라색, fg=보조색, font=("맑은 고딕", 9), anchor="w", justify="left", wraplength=820).pack(fill="x", padx=22, pady=(0, 8))
        tk.Label(hero, text=f"장부 위치: {snapshot['root']}", bg=연한보라색, fg=보조색, font=("맑은 고딕", 8), anchor="w").pack(fill="x", padx=22, pady=(0, 14))

        actions = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        actions.pack(fill="x", pady=(0, 16))
        ttk.Button(actions, text="새로고침", command=self.refresh).pack(side="left", padx=(16, 4), pady=14)
        ttk.Button(actions, text="내부 작업 계약 등록", style="강조.TButton", command=self.register_team_contract).pack(side="left", padx=4, pady=14)
        tk.Label(actions, text="실행은 기존 Kill Switch와 담당 단계의 별도 점유를 통과해야 합니다.", bg=카드색, fg=보조색, font=("맑은 고딕", 8), anchor="w").pack(side="left", padx=10)

        teams = tk.Frame(self.content, bg=배경색)
        teams.pack(fill="x")
        for column in range(4):
            teams.columnconfigure(column, weight=1)
        for index, team in enumerate(snapshot["teams"]):
            row, column = divmod(index, 4)
            card = tk.Frame(teams, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
            card.grid(row=row, column=column, sticky="nsew", padx=(0 if column == 0 else 8, 0), pady=(0, 8))
            state_text = " · ".join(f"{상태명.get(state, state)} {count}" for state, count in sorted(team["states"].items())) or "등록된 단계 없음"
            tk.Label(card, text=team["name"], bg=카드색, fg=본문색, font=("맑은 고딕", 10, "bold"), anchor="w").pack(fill="x", padx=14, pady=(11, 1))
            tk.Label(card, text=", ".join(team["workflows"]), bg=카드색, fg=보조색, font=("맑은 고딕", 8), anchor="w").pack(fill="x", padx=14)
            tk.Label(card, text=f"단계 {team['steps']} · {state_text}", bg=카드색, fg=보조색, font=("맑은 고딕", 8), anchor="w", wraplength=210, justify="left").pack(fill="x", padx=14, pady=(2, 11))

        detail = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        detail.pack(fill="both", expand=True, pady=(8, 0))
        tk.Label(detail, text="작업 단계", bg=카드색, fg=본문색, font=("맑은 고딕", 13, "bold"), anchor="w").pack(fill="x", padx=20, pady=(16, 6))
        table = self._tree(detail, (("team", "팀", 115), ("run", "작업 ID", 230), ("kind", "단계", 110), ("state", "상태", 110), ("attempts", "시도", 70)))
        self.team_step_details = {}
        for step in snapshot["steps"]:
            item_id = table.insert("", "end", values=(TEAMS[step["team"]]["name"], step["run"], step["kind"], 상태명.get(step["state"], step["state"]), step["attempts"]))
            self.team_step_details[item_id] = step
        table.bind("<Double-1>", lambda event: self.show_team_step_detail(table))
        if not snapshot["steps"]:
            table.insert("", "end", values=("-", "아직 등록된 계약이 없습니다.", "-", "-", "-"))

    def register_team_contract(self):
        dialog = 자동화작업입력창(self)
        self.wait_window(dialog)
        if not dialog.result:
            return
        try:
            register_contract(harness_workspace_root() / ".orchestration", **dialog.result)
        except Exception as exc:
            return self.error(exc, "작업 계약 등록 실패")
        self.status_text.set(f"{dialog.result['key']} 계약을 PENDING으로 등록했습니다.")
        self.show_page("팀 자동화")

    def show_team_step_detail(self, table):
        selected = table.selection()
        if not selected or selected[0] not in self.team_step_details:
            return
        step = self.team_step_details[selected[0]]
        dialog = 입력창(self, "작업 단계 상세", width=760, height=540)
        dialog.body.destroy()
        text = tk.Text(dialog, wrap="word", relief="flat", font=("맑은 고딕", 10), bg="#FFFCFD", fg=본문색, padx=20, pady=16)
        text.pack(fill="both", expand=True)
        text.insert("1.0", json.dumps(한글결과(step), ensure_ascii=False, indent=2))
        text.configure(state="disabled")

    def _tree(self, parent, columns):
        holder = tk.Frame(parent, bg=카드색)
        holder.pack(fill="both", expand=True, padx=18, pady=(0, 18))
        keys = [item[0] for item in columns]
        tree = ttk.Treeview(holder, columns=keys, show="headings", selectmode="browse")
        tree.tag_configure("홀수", background="#FFF9FB")
        tree.tag_configure("짝수", background=카드색)
        original_insert = tree.insert
        row_number = {"value": 0}

        def striped_insert(parent_id, index, iid=None, **kwargs):
            kwargs.setdefault("tags", ("짝수" if row_number["value"] % 2 == 0 else "홀수",))
            row_number["value"] += 1
            return original_insert(parent_id, index, iid=iid, **kwargs)

        tree.insert = striped_insert
        for key, label, width in columns:
            tree.heading(key, text=label)
            tree.column(key, width=width, minwidth=70, anchor="w")
        scroll = ttk.Scrollbar(holder, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        return tree

    def _result_box(self, parent):
        box = tk.Text(parent, wrap="word", state="disabled", relief="flat", borderwidth=0, font=("맑은 고딕", 10), bg="#FFFCFD", fg=본문색, padx=14, pady=12, highlightthickness=1, highlightbackground=테두리색)
        box.pack(fill="both", expand=True, pady=(10, 0))
        return box

    @staticmethod
    def _show_result(widget, value):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", json.dumps(한글결과(value), ensure_ascii=False, indent=2))
        widget.configure(state="disabled")

    def _background(self, label, operation, callback):
        self.status_text.set(f"{label} 처리 중…")

        def worker():
            try:
                result = operation()
                self.after(0, lambda: (callback(result), self.status_text.set(f"{label} 완료")))
            except Exception as exc:
                self.after(0, lambda err=exc: self.error(err, f"{label} 실패"))

        threading.Thread(target=worker, daemon=True).start()

    def analysis_box(self):
        tabs = ttk.Notebook(self.content)
        tabs.pack(fill="both", expand=True)
        job_tab = ttk.Frame(tabs, padding=18)
        mail_tab = ttk.Frame(tabs, padding=18)
        tabs.add(job_tab, text="외주 일감")
        tabs.add(mail_tab, text="메일 문의")
        self._build_job_analysis(job_tab)
        self._build_mail_analysis(mail_tab)

    def _build_job_analysis(self, parent):
        parent.columnconfigure(1, weight=1)
        parent.rowconfigure(7, weight=1)
        self.job_vars = {key: tk.StringVar() for key in ("title", "url", "budget", "deadline", "skills", "rating")}
        labels = (("일감 제목", "title"), ("Upwork 링크", "url"), ("예산", "budget"), ("마감일(일)", "deadline"), ("필요 기술(쉼표)", "skills"), ("고객 평점", "rating"))
        for row, (label, key) in enumerate(labels):
            ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", padx=(0, 12), pady=4)
            ttk.Entry(parent, textvariable=self.job_vars[key]).grid(row=row, column=1, sticky="ew", pady=4)
        ttk.Label(parent, text="일감 설명").grid(row=6, column=0, sticky="nw", padx=(0, 12), pady=4)
        self.job_description = tk.Text(parent, height=7, wrap="word", relief="flat", borderwidth=0, bg="#FFFCFD", fg=본문색, padx=10, pady=8, highlightthickness=1, highlightbackground=테두리색)
        self.job_description.grid(row=6, column=1, sticky="nsew", pady=4)
        actions = ttk.Frame(parent)
        actions.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        ttk.Button(actions, text="일감 분석", style="강조.TButton", command=self.run_job_analysis).pack(side="left")
        ttk.Button(actions, text="업무 초안 만들기", command=self.create_work_from_analysis).pack(side="left", padx=6)
        ttk.Button(actions, text="검수로 보내기", command=self.start_review_from_analysis).pack(side="left")
        self.job_output = tk.Text(parent, height=12, wrap="word", state="disabled", relief="flat", borderwidth=0, bg="#FFFCFD", fg=본문색, padx=12, pady=10, highlightthickness=1, highlightbackground=테두리색)
        self.job_output.grid(row=8, column=0, columnspan=2, sticky="nsew", pady=(10, 0))
        parent.rowconfigure(8, weight=1)

    def run_job_analysis(self):
        try:
            title = self.job_vars["title"].get().strip()
            description = self.job_description.get("1.0", "end-1c").strip()
            if not title or not description:
                raise ValueError("일감 제목과 설명을 입력하세요.")
            payload = {
                "title": title, "description": description, "url": self.job_vars["url"].get(),
                "budget": float(self.job_vars["budget"].get()) if self.job_vars["budget"].get().strip() else None,
                "deadline_days": int(self.job_vars["deadline"].get()) if self.job_vars["deadline"].get().strip() else None,
                "skills": [item.strip() for item in self.job_vars["skills"].get().split(",") if item.strip()],
                "client_rating": float(self.job_vars["rating"].get()) if self.job_vars["rating"].get().strip() else None,
            }
        except ValueError as exc:
            return messagebox.showwarning("입력 확인", str(exc))

        def done(result):
            self.latest_analysis = result
            self._show_result(self.job_output, result)

        self._background("외주 일감 분석", lambda: analyze_job_submission(payload), done)

    def _build_mail_analysis(self, parent):
        self.mail_source = tk.StringVar(value="가져올 메일 JSON 파일을 선택하세요.")
        top = ttk.Frame(parent)
        top.pack(fill="x")
        ttk.Button(top, text="메일 JSON 선택", command=self.choose_mail_export).pack(side="left")
        ttk.Label(top, textvariable=self.mail_source).pack(side="left", padx=10, fill="x", expand=True)
        actions = ttk.Frame(parent)
        actions.pack(fill="x", pady=(10, 0))
        ttk.Button(actions, text="읽기 전용 분석", style="강조.TButton", command=self.run_mail_analysis).pack(side="left")
        ttk.Button(actions, text="업무 초안 만들기", command=self.create_work_from_analysis).pack(side="left", padx=6)
        ttk.Button(actions, text="검수로 보내기", command=self.start_review_from_analysis).pack(side="left")
        ttk.Label(parent, text="메일을 보내거나 삭제하지 않으며 첨부파일 내용도 열지 않습니다.").pack(fill="x", pady=(10, 0))
        self.mail_output = self._result_box(parent)

    def choose_mail_export(self):
        source = filedialog.askopenfilename(title="메일 JSON 선택", filetypes=(("JSON 파일", "*.json"), ("모든 파일", "*.*")))
        if source:
            self.mail_source.set(source)

    def run_mail_analysis(self):
        source = Path(self.mail_source.get())
        if not source.is_file():
            return messagebox.showwarning("파일 선택 필요", "분석할 메일 JSON 파일을 선택하세요.")

        def done(results):
            if not results:
                return messagebox.showinfo("분석 결과", "가져온 메일이 없습니다.")
            result = dict(results[0])
            result["kind"] = "MAIL"
            self.latest_analysis = result
            self._show_result(self.mail_output, {"분석한 메일 수": len(results), "첫 번째 결과": result})

        self._background("메일 문의 분석", lambda: analyze_gmail_export(source), done)

    def create_work_from_analysis(self):
        if not self.latest_analysis:
            return messagebox.showwarning("분석 결과 필요", "먼저 외주 일감이나 메일을 분석하세요.")
        customers = self.repo.list_items("customers")
        if not customers:
            messagebox.showinfo("고객 등록 필요", "업무 초안을 만들기 전에 고객을 먼저 등록하세요.")
            return self.show_page("고객")
        draft = analysis_to_work_draft(self.latest_analysis)
        dialog = 업무입력창(self, customers)
        dialog.title_var.set(draft["title"])
        dialog.work_type.set(업무유형명[draft["work_type"]])
        dialog.priority.set(우선순위명[draft["priority"]])
        dialog.description.insert("1.0", draft["description"])
        self.wait_window(dialog)
        if dialog.result:
            try:
                self.repo.create_work(**dialog.result)
                self.status_text.set("분석 결과로 업무 초안을 만들었습니다.")
                self.show_page("업무")
            except Exception as exc:
                self.error(exc)

    def start_review_from_analysis(self):
        if not self.latest_analysis:
            return messagebox.showwarning("분석 결과 필요", "먼저 외주 일감이나 메일을 분석하세요.")
        kind = self.latest_analysis.get("kind", "ANALYSIS")
        result = self.latest_analysis.get("analysis") or self.latest_analysis.get("score") or {}
        self.review_case = ReviewCase(f"case-{uuid.uuid4().hex[:10]}", {"source_type": kind}, sanitize(result))
        save_review_case(self.review_case, str(self.review_file))
        self.show_page("검수")
        self.status_text.set("새 검수 케이스를 만들었습니다.")

    def review(self):
        if self.review_case is None and self.review_file.exists():
            try:
                cases = json.loads(self.review_file.read_text(encoding="utf-8"))
                if cases:
                    self.review_case = load_review_case(next(reversed(cases)), str(self.review_file))
            except (OSError, ValueError, json.JSONDecodeError):
                self.review_case = None
        card = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        card.pack(fill="both", expand=True)
        header = tk.Frame(card, bg=카드색)
        header.pack(fill="x", padx=20, pady=(18, 8))
        self.review_status_var = tk.StringVar()
        tk.Label(header, text="♡  검수 흐름", bg=카드색, fg=본문색, font=("맑은 고딕", 14, "bold")).pack(side="left")
        tk.Label(header, textvariable=self.review_status_var, bg=카드색, fg=보조색, font=("맑은 고딕", 10)).pack(side="right")
        actions = tk.Frame(card, bg=카드색)
        actions.pack(fill="x", padx=16, pady=(0, 10))
        for label, action in (("Codex 검수", "codex"), ("결과 통합", "integrate"), ("Claude 검수", "claude"), ("내 승인", "approve"), ("최종 검증", "verify"), ("Phi 학습 저장", "learn")):
            ttk.Button(actions, text=label, command=lambda a=action: self.review_action(a)).pack(side="left", padx=4)
        ttk.Button(actions, text="검수 JSON 반영", command=self.apply_review_json).pack(side="left", padx=4)
        self.review_output = tk.Text(card, wrap="word", state="disabled", relief="flat", borderwidth=0, bg="#FFFCFD", fg=본문색, padx=12, pady=10, highlightthickness=1, highlightbackground=테두리색)
        self.review_output.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.refresh_review_display()

    def refresh_review_display(self):
        if not hasattr(self, "review_status_var"):
            return
        if not self.review_case:
            self.review_status_var.set("검수 케이스 없음")
            self._show_result(self.review_output, {"안내": "분석함에서 결과를 검수로 보내세요."})
            return
        self.review_status_var.set(검수상태명.get(self.review_case.status.value, self.review_case.status.value))
        self._show_result(self.review_output, {"상태": self.review_status_var.get(), "처리 기록": self.review_case.history})

    def review_action(self, action):
        case = self.review_case
        if not case:
            return messagebox.showwarning("검수 케이스 필요", "분석함에서 결과를 검수로 보내세요.")
        try:
            if action == "codex":
                return self._background("Codex 검수", lambda: request_codex_review(case), lambda value: self._apply_gateway_review("codex", value))
            if action == "integrate":
                findings = case.codex_review.get("findings", []) if case.codex_review else []
                improvements = case.codex_review.get("improvements", []) if case.codex_review else []
                case.integrate({"phi_result": case.phi_result, "codex_findings": findings, "improvements": improvements})
            elif action == "claude":
                return self._background("Claude 검수", lambda: request_claude_review(case), lambda value: self._apply_gateway_review("claude", value))
            elif action == "approve":
                if not messagebox.askyesno("사용자 승인", "현재 통합 결과를 승인할까요?"):
                    return
                case.approve(True, "사용자 승인")
            elif action == "verify":
                return self._background("최종 검증", lambda: request_claude_verification(case), lambda value: self._apply_gateway_review("verify", value))
            elif action == "learn":
                case.sanitize_for_phi()
                case.mark_phi_learning_ready()
                save_phi_learning_case(case, str(self.learning_file))
            save_review_case(case, str(self.review_file))
            self.refresh_review_display()
        except Exception as exc:
            self.error(exc, "검수 순서 확인")

    def _apply_gateway_review(self, reviewer, value):
        try:
            if value.get("status") != "REVIEWED" and reviewer != "verify":
                return messagebox.showinfo("검수 대기", "검수 연결 주소가 설정되지 않았거나 검수 결과가 아직 준비되지 않았습니다.\n검수 JSON 파일로도 반영할 수 있습니다.")
            if reviewer == "codex":
                self.review_case.add_codex_review(value)
            elif reviewer == "claude":
                self.review_case.add_claude_review(value)
            elif reviewer == "verify":
                if value.get("passed") is not True:
                    return messagebox.showinfo("검증 대기", "최종 검증 결과가 아직 준비되지 않았습니다.")
                self.review_case.verify_with_claude(value)
            save_review_case(self.review_case, str(self.review_file))
            self.refresh_review_display()
        except Exception as exc:
            self.error(exc, "검수 결과 반영 실패")

    def apply_review_json(self):
        if not self.review_case:
            return messagebox.showwarning("검수 케이스 필요", "먼저 검수 케이스를 만드세요.")
        source = filedialog.askopenfilename(title="검수 JSON 선택", filetypes=(("JSON 파일", "*.json"),))
        if not source:
            return
        try:
            value = json.loads(Path(source).read_text(encoding="utf-8-sig"))
            mapping = {Status.PHI_ANALYZED: "codex", Status.RESULTS_INTEGRATED: "claude", Status.USER_APPROVED: "verify"}
            reviewer = mapping.get(self.review_case.status)
            if not reviewer:
                raise ValueError("현재 단계에서는 검수 JSON을 반영할 수 없습니다.")
            self._apply_gateway_review(reviewer, value)
        except Exception as exc:
            self.error(exc, "검수 JSON 오류")

    def works(self):
        toolbar = tk.Frame(self.content, bg=배경색)
        toolbar.pack(fill="x", pady=(0, 12))
        ttk.Button(toolbar, text="+ 새 업무", style="강조.TButton", command=self.new_work).pack(side="left")
        ttk.Button(toolbar, text="수정", command=self.edit_work).pack(side="left", padx=6)
        ttk.Button(toolbar, text="상태 변경", command=self.change_work_status).pack(side="left")
        ttk.Button(toolbar, text="PC로 보내기", command=self.dispatch_selected_work_to_pc).pack(side="left", padx=6)
        self.search_var = tk.StringVar()
        ttk.Entry(toolbar, textvariable=self.search_var, width=30).pack(side="right")
        ttk.Label(toolbar, text="업무 검색").pack(side="right", padx=8)
        panel = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        panel.pack(fill="both", expand=True)
        self.work_tree = self._tree(panel, (("title", "업무", 260), ("customer", "고객", 180), ("status", "상태", 110), ("priority", "우선순위", 90), ("amount", "예상 금액", 130), ("due", "마감일", 110)))
        self.work_tree.bind("<<TreeviewSelect>>", self.show_work_detail)
        self.search_var.trace_add("write", lambda *_: self.fill_works())
        self.fill_works()

    def fill_works(self):
        if not hasattr(self, "work_tree") or not self.work_tree.winfo_exists():
            return
        self.work_tree.delete(*self.work_tree.get_children())
        customers = {item["id"]: item["name"] for item in self.repo.list_items("customers")}
        query = self.search_var.get().strip().lower()
        for item in sorted(self.repo.list_items("work_items"), key=lambda x: x.get("updated_at", ""), reverse=True):
            haystack = f"{item.get('title', '')} {customers.get(item.get('customer_id'), '')} {item.get('description', '')}".lower()
            if query and query not in haystack:
                continue
            self.work_tree.insert("", "end", iid=item["id"], values=(item["title"], customers.get(item["customer_id"], "알 수 없음"), 상태명.get(item["status"], item["status"]), 우선순위명.get(item["priority"], item["priority"]), 금액표시(item.get("expected_amount")), item.get("due_date") or "-"))

    def selected(self, tree):
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("선택 필요", "항목을 먼저 선택하세요.")
            return None
        return selected[0]

    def show_work_detail(self, _event=None):
        selected = self.work_tree.selection()
        if selected:
            item = next(entry for entry in self.repo.list_items("work_items") if entry["id"] == selected[0])
            self.status_text.set(f"{item['title']} · {상태명.get(item['status'], item['status'])} · 최종 수정 {날짜표시(item.get('updated_at'))}")

    def new_work(self):
        customers = self.repo.list_items("customers")
        if not customers:
            messagebox.showinfo("고객 등록 필요", "업무를 만들기 전에 고객을 먼저 등록해 주세요.")
            return self.show_page("고객")
        dialog = 업무입력창(self, customers)
        self.wait_window(dialog)
        if dialog.result:
            try:
                self.repo.create_work(**dialog.result)
                self.refresh()
                self.status_text.set("새 업무를 만들었습니다.")
            except Exception as exc:
                self.error(exc)

    def edit_work(self):
        work_id = self.selected(self.work_tree)
        if not work_id:
            return
        work = next(item for item in self.repo.list_items("work_items") if item["id"] == work_id)
        dialog = 업무입력창(self, self.repo.list_items("customers"), work)
        self.wait_window(dialog)
        if dialog.result:
            values = dict(dialog.result)
            values.pop("customer_id")
            try:
                self.repo.update_work(work_id, **values)
                self.refresh()
                self.status_text.set("업무 내용을 수정했습니다.")
            except Exception as exc:
                self.error(exc)

    def change_work_status(self):
        work_id = self.selected(self.work_tree)
        if not work_id:
            return
        item = next(entry for entry in self.repo.list_items("work_items") if entry["id"] == work_id)
        allowed = self.repo.allowed_work_transitions(item["status"])
        if not allowed:
            return messagebox.showinfo("변경 불가", "완료된 업무는 다른 상태로 변경할 수 없습니다.")
        dialog = 입력창(self, "업무 상태 변경", height=220)
        allowed_labels = [상태명[value] for value in allowed]
        target = tk.StringVar(value=allowed_labels[0])
        dialog.field(0, "새 상태", target, allowed_labels)
        dialog.buttons(1, lambda: (setattr(dialog, "result", 상태코드[target.get()]), dialog.destroy()))
        self.wait_window(dialog)
        if dialog.result:
            try:
                self.repo.transition_work(work_id, dialog.result)
                self.refresh()
                self.status_text.set("업무 상태를 변경했습니다.")
            except Exception as exc:
                self.error(exc)

    def dispatch_selected_work_to_pc(self):
        work_id = self.selected(self.work_tree)
        if not work_id:
            return
        try:
            request = self.repo.dispatch_work_to_pc(work_id)
            self.refresh()
            self.status_text.set(f"PC 큐로 전송: {request['task_id']}")
        except Exception as exc:
            self.error(exc, "PC 전송 실패")

    def customers(self):
        toolbar = tk.Frame(self.content, bg=배경색)
        toolbar.pack(fill="x", pady=(0, 12))
        ttk.Button(toolbar, text="+ 새 고객", style="강조.TButton", command=self.new_customer).pack(side="left")
        ttk.Button(toolbar, text="수정", command=self.edit_customer).pack(side="left", padx=6)
        panel = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        panel.pack(fill="both", expand=True)
        self.customer_tree = self._tree(panel, (("name", "고객명", 300), ("relationship", "관계", 150), ("status", "활동 상태", 130), ("created", "등록일", 170)))
        for item in sorted(self.repo.list_items("customers"), key=lambda x: x.get("updated_at", ""), reverse=True):
            self.customer_tree.insert("", "end", iid=item["id"], values=(item["name"], 관계명.get(item.get("relationship"), item.get("relationship", "-")), "활성" if item.get("lifecycle_status") == "ACTIVE" else "비활성", 날짜표시(item.get("created_at"))))

    def new_customer(self):
        dialog = 고객입력창(self)
        self.wait_window(dialog)
        if dialog.result:
            try:
                self.repo.create_customer(**dialog.result)
                self.refresh()
                self.status_text.set("새 고객을 등록했습니다.")
            except Exception as exc:
                self.error(exc)

    def edit_customer(self):
        customer_id = self.selected(self.customer_tree)
        if not customer_id:
            return
        customer = next(item for item in self.repo.list_items("customers") if item["id"] == customer_id)
        dialog = 고객입력창(self, customer)
        self.wait_window(dialog)
        if dialog.result:
            try:
                self.repo.update_customer(customer_id, **dialog.result)
                self.refresh()
                self.status_text.set("고객 정보를 수정했습니다.")
            except Exception as exc:
                self.error(exc)

    def payments(self):
        toolbar = tk.Frame(self.content, bg=배경색)
        toolbar.pack(fill="x", pady=(0, 12))
        ttk.Button(toolbar, text="+ 수금 내역", style="강조.TButton", command=self.new_payment).pack(side="left")
        panel = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        panel.pack(fill="both", expand=True)
        tree = self._tree(panel, (("work", "업무", 300), ("amount", "금액", 150), ("status", "상태", 130), ("planned", "예정일", 130), ("paid", "입금일", 130)))
        works = {item["id"]: item["title"] for item in self.repo.list_items("work_items")}
        for item in reversed(self.repo.list_items("payments")):
            tree.insert("", "end", values=(works.get(item["work_id"], "알 수 없는 업무"), 금액표시(item["amount"]), 상태명.get(item["status"], item["status"]), item.get("planned_date") or "-", item.get("paid_date") or "-"))

    def new_payment(self):
        works = self.repo.list_items("work_items")
        if not works:
            return messagebox.showinfo("업무 등록 필요", "수금 내역을 추가하기 전에 업무를 먼저 등록해 주세요.")
        dialog = 수금입력창(self, works)
        self.wait_window(dialog)
        if dialog.result:
            try:
                self.repo.add_payment(**dialog.result)
                self.refresh()
                self.status_text.set("수금 내역을 추가했습니다.")
            except Exception as exc:
                self.error(exc)

    def studio_page(self):
        from studio_app import StudioFrame
        self.minsize(1180, 840)
        if not hasattr(self, "studio"):
            self.studio = StudioFrame(self.content)
        self.studio.pack(fill="both", expand=True)

    def blog_page(self):
        app_dir = blog_generator_app_dir()
        if str(app_dir) not in sys.path:
            sys.path.insert(0, str(app_dir))
        try:
            from blog_app import BlogApp
        except Exception as exc:
            panel = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
            panel.pack(fill="both", expand=True)
            tk.Label(panel, text="블로그 생성기를 불러오지 못했어요.", bg=카드색, fg=본문색, font=("맑은 고딕", 11, "bold")).pack(padx=24, pady=(24, 6), anchor="w")
            tk.Label(panel, text=str(exc), bg=카드색, fg=보조색, font=("맑은 고딕", 9), wraplength=760, justify="left").pack(padx=24, pady=(0, 16), anchor="w")
            return
        self.blog_app = BlogApp(self.content)
        self.blog_app.pack(fill="both", expand=True)

    def system(self):
        settings = self._resolved_settings()
        queue_root = self._resolved_queue_root()
        try:
            state = get_state(str(queue_root))
            status = build_status(queue_root=str(queue_root))
        except Exception as exc:
            state = {"state": "UNKNOWN", "reason": str(exc)}
            status = {}

        self._sync_queue_root.set(str(queue_root))
        self.setting_queue_root = tk.StringVar(value=self._sync_queue_root.get())
        self.setting_data_root = tk.StringVar(value=str(settings.data_root or self.repo.root))
        self.setting_role = tk.StringVar(value=settings.device_role)
        self.setting_auto_enabled = tk.BooleanVar(value=settings.auto_sync_enabled)
        self.setting_auto_minutes = tk.StringVar(value=str(settings.auto_sync_minutes))

        sync_card = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        sync_card.pack(fill="x", pady=(0, 16))
        tk.Label(sync_card, text="♡  PC 동기화 · 실시간", bg=카드색, fg=본문색, font=("맑은 고딕", 14, "bold"), anchor="w").pack(fill="x", padx=20, pady=(18, 4))
        tk.Label(sync_card, text="양쪽 장비에서 같은 큐를 사용하면 동기화 결과가 거의 실시간으로 반영됩니다.", bg=카드색, fg=보조색, font=("맑은 고딕", 9), anchor="w").pack(fill="x", padx=20, pady=(2, 10))
        sync_health = self.repo.sync_environment_health()
        tk.Label(sync_card, text=f"동기화 환경: {'정상' if sync_health.get('ready') else '점검 필요'}", bg=카드색, fg=본문색, font=("맑은 고딕", 9, "bold"), anchor="w").pack(fill="x", padx=20)
        if sync_health.get("errors"):
            tk.Label(sync_card, text=f"점검 알림: {', '.join(sync_health['errors'])}", bg=카드색, fg="#B33C57", font=("맑은 고딕", 8), anchor="w").pack(fill="x", padx=20, pady=(2, 0))
        sync_actions = tk.Frame(sync_card, bg=카드색)
        sync_actions.pack(fill="x", padx=16, pady=(0, 18))
        ttk.Button(sync_actions, text="동기화 즉시 실행", command=self.run_pc_sync_now).pack(side="left", padx=4)
        ttk.Button(sync_actions, text="자동 동기화 다시 시작", command=self._start_auto_sync).pack(side="left", padx=4)
        card = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        card.pack(fill="x", pady=(0, 16))
        tk.Label(card, text="♡  자동화 안전 제어", bg=카드색, fg=본문색, font=("맑은 고딕", 14, "bold"), anchor="w").pack(fill="x", padx=20, pady=(18, 4))
        tk.Label(card, text=f"현재 상태: {상태명.get(state.get('state'), '확인 불가')}", bg=카드색, fg=본문색, font=("맑은 고딕", 12), anchor="w").pack(fill="x", padx=20)
        tk.Label(card, text=f"사유: {state.get('reason') or '-'}", bg=카드색, fg=보조색, font=("맑은 고딕", 9), anchor="w").pack(fill="x", padx=20, pady=(2, 10))
        buttons = tk.Frame(card, bg=카드색)
        buttons.pack(fill="x", padx=16, pady=(0, 18))
        for label, target in (("정상화", "NORMAL"), ("일시 정지", "PAUSED"), ("긴급 중지", "EMERGENCY_STOP"), ("복구 확인 단계", "RECOVERY_REQUIRED")):
            ttk.Button(buttons, text=label, command=lambda t=target: self.change_automation(t)).pack(side="left", padx=4)
        info = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        info.pack(fill="both", expand=True)
        tk.Label(info, text="✿  운영 정보", bg=카드색, fg=본문색, font=("맑은 고딕", 14, "bold"), anchor="w").pack(fill="x", padx=20, pady=(18, 10))
        queue = status.get("pc_queue", {})
        queue_summary = (
            f"대기 {queue.get('requests', 0)}건 · 처리 {queue.get('processing', 0)}건 · "
            f"완료 {queue.get('results', 0)}건 · 실패 {queue.get('failed', 0)}건"
            if queue and "error" not in queue else "확인 불가"
        )
        last_event = status.get("last_event") or {}
        event_summary = (
            f"{날짜표시(last_event.get('at'))} · 처리 {last_event.get('processed', 0)}건 · "
            f"등록 {last_event.get('registered', 0)}건"
            if last_event else "없음"
        )
        rows = (
            ("자료 저장 위치", str(self.repo.root)),
            ("보드 업무 건수", f"{len(self.repo.list_items('work_items'))}건"),
            ("PC 작업 대기열", queue_summary),
            ("마지막 운영 기록", event_summary),
        )
        for label, value in rows:
            row = tk.Frame(info, bg=카드색)
            row.pack(fill="x", padx=20, pady=5)
            tk.Label(row, text=label, width=18, bg=카드색, fg=보조색, font=("맑은 고딕", 9), anchor="w").pack(side="left")
            tk.Label(row, text=value, bg=카드색, fg=본문색, font=("맑은 고딕", 9), anchor="w").pack(side="left", fill="x", expand=True)
        tools = tk.Frame(info, bg=카드색)
        tools.pack(anchor="w", padx=16, pady=18)
        ttk.Button(tools, text="자료 백업 만들기", command=self.backup).pack(side="left", padx=4)
        ttk.Button(tools, text="기존 업무 가져오기", command=self.import_legacy).pack(side="left", padx=4)
        ttk.Button(tools, text="공유 설정 저장", command=self.save_system_settings).pack(side="left", padx=4)

        config_card = tk.Frame(self.content, bg=카드색, highlightthickness=1, highlightbackground=테두리색)
        config_card.pack(fill="x", pady=(0, 16))
        tk.Label(config_card, text="♡  실행 설정(동일 실행을 위해 공유 권장)", bg=카드색, fg=본문색, font=("맑은 고딕", 14, "bold"), anchor="w").pack(fill="x", padx=20, pady=(18, 4))
        self._build_labeled_field(config_card, "데이터 루트", self.setting_data_root)
        self._build_labeled_field(config_card, "PC 큐 루트", self.setting_queue_root)
        self._build_labeled_field(config_card, "자동 동기화(분)", self.setting_auto_minutes)
        tk.Label(config_card, text="자동 동기화", bg=카드색, fg=보조색, font=("맑은 고딕", 9), anchor="w").pack(anchor="w", padx=20, pady=(8, 4))
        ttk.Checkbutton(config_card, text="활성화", variable=self.setting_auto_enabled).pack(anchor="w", padx=28)

        tk.Label(config_card, text="기기 역할", bg=카드색, fg=보조색, font=("맑은 고딕", 9), anchor="w").pack(anchor="w", padx=20, pady=(8, 4))
        ttk.Combobox(config_card, textvariable=self.setting_role, state="readonly", values=("LAPTOP", "PC", "DESKTOP", "NOTEBOOK")).pack(anchor="w", padx=20)
        ttk.Button(config_card, text="공유 설정 저장(현재 세션 반영)", command=self.save_system_settings).pack(side="left", padx=20, pady=(12, 16))

    def _build_labeled_field(self, parent, label, variable):
        row = tk.Frame(parent, bg=카드색)
        row.pack(fill="x", padx=20, pady=(6, 6))
        tk.Label(row, text=label, width=16, bg=카드색, fg=보조색, font=("맑은 고딕", 9), anchor="w").pack(side="left")
        if isinstance(variable, tk.BooleanVar):
            check = ttk.Checkbutton(row, text="", variable=variable)
            check.pack(side="left")
        else:
            ttk.Entry(row, textvariable=variable).pack(side="left", fill="x", expand=True)

    def run_pc_sync_now(self):
        self._run_pc_sync("수동 동기화", keep_timer=False)

    def save_system_settings(self):
        settings = self._resolved_settings()
        try:
            auto_minutes = int(self.setting_auto_minutes.get().strip() or 0)
        except ValueError as exc:
            return self.error(exc, "자동 동기화 설정 오류")
        old_data_root = str(self.repo.root)
        old_queue_root = str(settings.queue_root or "")
        data_root = self.setting_data_root.get().strip()
        queue_root = self.setting_queue_root.get().strip()
        self.repo.write_settings(
            data_root=data_root,
            queue_root=queue_root,
            device_role=self.setting_role.get(),
            auto_sync_enabled=self.setting_auto_enabled.get(),
            auto_sync_minutes=auto_minutes,
        )
        self._resolved_settings()
        self._start_auto_sync()
        self._start_queue_watch()
        if data_root and data_root != old_data_root:
            self.status_text.set("데이터 루트 변경은 다음 실행 시 반영됩니다.")
        elif queue_root != old_queue_root:
            self.status_text.set("PC 큐 루트 설정이 저장되어 즉시 반영됩니다.")
            self.refresh()
        else:
            self.status_text.set("설정을 저장했습니다.")

    def change_automation(self, target):
        reason = simpledialog.askstring("변경 사유", "자동화 상태를 변경하는 사유를 입력하세요.", parent=self)
        if not reason:
            return
        try:
            set_state(target, reason, actor="사용자")
            self.refresh()
            self.status_text.set(f"자동화 상태를 '{상태명[target]}'(으)로 변경했습니다.")
        except Exception as exc:
            self.error(exc, "상태 변경 실패")

    def backup(self):
        try:
            path = self.repo.backup("사용자")
            messagebox.showinfo("백업 완료", f"자료 백업을 만들었습니다.\n{path}")
        except Exception as exc:
            self.error(exc, "백업 실패")

    def import_legacy(self):
        source = filedialog.askopenfilename(
            title="기존 업무 자료 선택", initialdir=str(Path.home() / "AleFrontier"),
            filetypes=(("JSON 파일", "*.json"),),
        )
        if not source:
            return
        try:
            preview = self.repo.migration_preview(source)
            if not messagebox.askyesno(
                "기존 업무 가져오기",
                f"기존 업무 {preview['source_count']}건을 확인했습니다.\n"
                "원본의 메일 본문과 입력 내용은 가져오지 않고 안전한 요약만 복사합니다.\n계속할까요?",
            ):
                return
            self.repo.backup("가져오기-전")
            result = self.repo.import_legacy_records(source)
            messagebox.showinfo(
                "가져오기 완료",
                f"가져온 업무: {result['imported']}건\n이미 있던 업무: {result['skipped']}건",
            )
            self.show_page("업무")
        except Exception as exc:
            self.error(exc, "가져오기 실패")

    def error(self, exc: Exception, title: str = "처리 실패"):
        known = {
            "customer name is required": "고객명을 입력하세요.",
            "title, customer, work type, and valid priority are required": "업무 필수 항목을 확인하세요.",
            "title, work type, and valid priority are required": "업무 필수 항목을 확인하세요.",
            "expected amount cannot be negative": "예상 금액을 올바르게 입력하세요.",
            "payment amount/status invalid": "수금 금액과 상태를 확인하세요.",
        }
        messagebox.showerror(title, known.get(str(exc), f"요청을 처리하지 못했습니다.\n{exc}"))


if __name__ == "__main__":
    관제실().mainloop()
