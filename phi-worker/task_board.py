"""Local task board for approved Gmail and Phi recommendations."""
import tkinter as tk
from tkinter import messagebox, ttk

from laptop_agent import _read, DATA_FILE, update_record_status


def task_values(record):
    recommendation = record.get("result", {}).get("recommendation", {})
    return (
        record.get("id", ""),
        record.get("task", ""),
        record.get("status", ""),
        record.get("result", {}).get("analysis_status", ""),
        recommendation.get("next_action", ""),
    )


class TaskBoard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AleFrontier 업무 목록")
        self.geometry("920x480")
        self.table = ttk.Treeview(self, columns=("id", "stage", "status", "phi", "next"), show="headings")
        for key, label, width in (("id", "업무 ID", 120), ("stage", "단계", 180), ("status", "상태", 120), ("phi", "Phi 분석", 130), ("next", "다음 행동", 330)):
            self.table.heading(key, text=label)
            self.table.column(key, width=width, anchor="w")
        self.table.pack(fill="both", expand=True, padx=12, pady=12)
        buttons = ttk.Frame(self); buttons.pack(pady=(0, 12))
        ttk.Button(buttons, text="새로고침", command=self.refresh).pack(side="left", padx=3)
        for label, status in (("승인", "APPROVED"), ("보류", "ON_HOLD"), ("진행", "IN_PROGRESS"), ("완료", "COMPLETED")):
            ttk.Button(buttons, text=label, command=lambda value=status: self.set_status(value)).pack(side="left", padx=3)
        self.refresh()

    def refresh(self):
        self.table.delete(*self.table.get_children())
        for record in _read(DATA_FILE):
            self.table.insert("", "end", values=task_values(record))

    def set_status(self, status):
        selection = self.table.selection()
        if not selection:
            return messagebox.showwarning("업무 선택 필요", "상태를 바꿀 업무를 선택하세요.")
        record_id = self.table.item(selection[0], "values")[0]
        update_record_status(record_id, status, "user updated in task board")
        self.refresh()


if __name__ == "__main__":
    TaskBoard().mainloop()
