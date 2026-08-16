"""Small local operations screen. It displays counters, never mail content."""

import json
import tkinter as tk
from tkinter import ttk

from monitor_status import build_status


표시명 = {
    "work_count": "업무 수", "work_status_counts": "업무 상태별 수",
    "analysis_status_counts": "분석 상태별 수", "event_counts": "사건별 수",
    "failure_counts": "실패별 수", "last_event": "마지막 사건",
    "kill_switch": "자동화 안전 제어", "pc_queue": "PC 작업 대기열",
    "state": "상태", "updated_at": "수정 시각", "reason": "사유",
    "error": "오류", "requests": "대기", "processing": "처리 중",
    "results": "완료 결과", "recovery": "복구 대기", "failed": "실패",
    "quarantine": "격리", "stale_claims": "응답 중단 작업",
}


def 한글표시(value):
    if isinstance(value, dict):
        return {표시명.get(key, key): 한글표시(item) for key, item in value.items()}
    if isinstance(value, list):
        return [한글표시(item) for item in value]
    return value


class OperationsMonitor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AleFrontier · 운영 현황")
        self.geometry("680x440")
        self.output = tk.Text(self, wrap="word", state="disabled")
        self.output.pack(fill="both", expand=True, padx=12, pady=12)
        ttk.Button(self, text="새로고침", command=self.refresh).pack(pady=(0, 12))
        self.refresh()

    def refresh(self):
        text = json.dumps(한글표시(build_status()), ensure_ascii=False, indent=2)
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)
        self.output.configure(state="disabled")


if __name__ == "__main__":
    OperationsMonitor().mainloop()
