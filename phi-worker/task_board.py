"""Local task board and manual subscription review controls."""
import json
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from laptop_agent import DATA_FILE, _read, update_record_status
from manual_review import apply_review, export_packet, start_case
from pc_sync import dispatch_to_pc, sync_pc_results
from review_pipeline import Status, load_review_case, save_phi_learning_case, save_review_case

CASE_FILE = Path.home() / "AleFrontier" / "review_cases.json"
PACKET_DIR = Path.home() / "AleFrontier" / "review_packets"

상태명 = {
    "DRAFT": "초안", "APPROVED": "승인", "ON_HOLD": "보류",
    "IN_PROGRESS": "진행 중", "COMPLETED": "완료", "FAILED": "실패",
    "QUEUED": "대기", "NOT_SENT": "전달 전", "RULE_ONLY": "규칙 분석",
}


def task_values(record):
    recommendation = record.get("result", {}).get("recommendation", {})
    return (record.get("id", ""), record.get("task", ""), record.get("status", ""),
            record.get("pc_sync", {}).get("status", ""), record.get("result", {}).get("analysis_status", ""), recommendation.get("next_action", ""))


def display_task_values(record):
    values = list(task_values(record))
    for index in (2, 3, 4):
        values[index] = 상태명.get(values[index], values[index])
    return tuple(values)


class TaskBoard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AleFrontier 업무 목록")
        self.geometry("1040x520")
        self.table = ttk.Treeview(self, columns=("id", "stage", "status", "pc", "phi", "next"), show="headings")
        for key, label, width in (("id", "업무 ID", 110), ("stage", "단계", 160), ("status", "상태", 105), ("pc", "PC 상태", 105), ("phi", "Phi 분석", 120), ("next", "다음 행동", 280)):
            self.table.heading(key, text=label); self.table.column(key, width=width, anchor="w")
        self.table.pack(fill="both", expand=True, padx=12, pady=12)
        buttons = ttk.Frame(self); buttons.pack(pady=(0, 12))
        ttk.Button(buttons, text="새로고침", command=self.refresh).pack(side="left", padx=3)
        for label, status in (("승인", "APPROVED"), ("보류", "ON_HOLD"), ("진행", "IN_PROGRESS"), ("완료", "COMPLETED")):
            ttk.Button(buttons, text=label, command=lambda value=status: self.set_status(value)).pack(side="left", padx=3)
        ttk.Separator(buttons, orient="vertical").pack(side="left", fill="y", padx=8)
        ttk.Button(buttons, text="Codex 패킷", command=lambda: self.review_action("codex")).pack(side="left", padx=3)
        ttk.Button(buttons, text="검수 결과 반영", command=self.apply_review_file).pack(side="left", padx=3)
        ttk.Button(buttons, text="사용자 승인", command=lambda: self.review_action("approve")).pack(side="left", padx=3)
        ttk.Button(buttons, text="Phi 학습 저장", command=lambda: self.review_action("learn")).pack(side="left", padx=3)
        ttk.Separator(buttons, orient="vertical").pack(side="left", fill="y", padx=8)
        ttk.Button(buttons, text="PC 전달", command=self.dispatch_pc).pack(side="left", padx=3)
        ttk.Button(buttons, text="PC 결과 동기화", command=self.sync_pc).pack(side="left", padx=3)
        self.refresh()

    def refresh(self):
        self.table.delete(*self.table.get_children())
        for record in _read(DATA_FILE): self.table.insert("", "end", values=display_task_values(record))

    def selected_id(self):
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("업무 선택 필요", "업무를 선택하세요."); return None
        return self.table.item(selection[0], "values")[0]

    def set_status(self, status):
        record_id = self.selected_id()
        if record_id:
            update_record_status(record_id, status, "user updated in task board"); self.refresh()

    def dispatch_pc(self):
        record_id = self.selected_id()
        if not record_id: return
        try:
            task = dispatch_to_pc(record_id)
            messagebox.showinfo("PC 전달", f"PC 작업 큐에 전달했습니다.\n{task['task_id']}")
            self.refresh()
        except Exception as exc: messagebox.showerror("PC 전달 오류", str(exc))

    def sync_pc(self):
        try:
            result = sync_pc_results()
            messagebox.showinfo("PC 결과 동기화", f"업데이트: {result['updated']}건")
            self.refresh()
        except Exception as exc: messagebox.showerror("PC 동기화 오류", str(exc))

    def review_action(self, action):
        record_id = self.selected_id()
        if not record_id: return
        try:
            case_id = f"review-{record_id}"
            case = start_case(record_id, case_file=str(CASE_FILE)) if action == "codex" else load_review_case(case_id, str(CASE_FILE))
            if not case: raise RuntimeError("먼저 Codex 패킷을 만드세요.")
            if action == "codex":
                path = export_packet(case, "CODEX", PACKET_DIR)
                messagebox.showinfo("Codex 검수", f"생성 파일을 Codex에 붙여넣고 JSON 결과를 저장하세요.\n{path}")
            elif action == "approve":
                case.approve(True, "user approved in task board"); save_review_case(case, str(CASE_FILE))
                path = export_packet(case, "CLAUDE_FINAL", PACKET_DIR)
                messagebox.showinfo("Claude 최종 검수", f"Claude 최종 검수 파일을 만들었습니다.\n{path}")
            elif action == "learn":
                case.sanitize_for_phi(); case.mark_phi_learning_ready(); save_phi_learning_case(case); save_review_case(case, str(CASE_FILE))
            self.refresh()
        except Exception as exc: messagebox.showerror("검수 흐름 오류", str(exc))

    def apply_review_file(self):
        record_id = self.selected_id()
        if not record_id: return
        case = load_review_case(f"review-{record_id}", str(CASE_FILE))
        if not case: return messagebox.showerror("검수 흐름 오류", "먼저 Codex 패킷을 만드세요.")
        reviewer = "CODEX" if case.status == Status.PHI_ANALYZED else "CLAUDE" if case.status == Status.RESULTS_INTEGRATED else "CLAUDE_FINAL" if case.status == Status.USER_APPROVED else None
        if not reviewer: return messagebox.showwarning("반영 불가", f"현재 검수 상태: {case.status.value}")
        source = filedialog.askopenfilename(filetypes=(("JSON", "*.json"),))
        if not source: return
        try:
            apply_review(case, reviewer, json.loads(Path(source).read_text(encoding="utf-8-sig"))); save_review_case(case, str(CASE_FILE))
            if case.status == Status.RESULTS_INTEGRATED: messagebox.showinfo("Claude 검수", str(export_packet(case, "CLAUDE", PACKET_DIR)))
            self.refresh()
        except Exception as exc: messagebox.showerror("검수 결과 오류", str(exc))


if __name__ == "__main__": TaskBoard().mainloop()
