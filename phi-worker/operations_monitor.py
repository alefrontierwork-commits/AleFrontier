"""Small local operations screen. It displays counters, never mail content."""

import json
import tkinter as tk
from tkinter import messagebox, ttk

from automation_control import EMERGENCY_STOP, PAUSED, RECOVERY_REQUIRED, resume, set_state
from monitor_status import build_status
from pc_sync import queue_root, recover_job


class OperationsMonitor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AleFrontier Operations Monitor")
        self.geometry("760x560")
        self.reason = tk.StringVar(value="MANUAL")
        self.task_id = tk.StringVar()
        controls = ttk.Frame(self); controls.pack(fill="x", padx=12, pady=(12, 0))
        ttk.Label(controls, text="사유").pack(side="left")
        ttk.Entry(controls, textvariable=self.reason, width=22).pack(side="left", padx=6)
        for label, state in (("일시 정지", PAUSED), ("긴급 정지", EMERGENCY_STOP), ("복구 점검", RECOVERY_REQUIRED)):
            ttk.Button(controls, text=label, command=lambda value=state: self.set_control(value)).pack(side="left", padx=3)
        ttk.Button(controls, text="재개", command=self.resume).pack(side="left", padx=3)
        recovery = ttk.Frame(self); recovery.pack(fill="x", padx=12, pady=(8, 0))
        ttk.Label(recovery, text="Recovery task ID").pack(side="left")
        ttk.Entry(recovery, textvariable=self.task_id, width=22).pack(side="left", padx=6)
        for label, action in (("재처리", "retry"), ("실패 처리", "fail"), ("격리", "quarantine")):
            ttk.Button(recovery, text=label, command=lambda value=action: self.recover(value)).pack(side="left", padx=3)
        self.output = tk.Text(self, wrap="word", state="disabled")
        self.output.pack(fill="both", expand=True, padx=12, pady=12)
        ttk.Button(self, text="Refresh", command=self.refresh).pack(pady=(0, 12))
        self.refresh()

    def set_control(self, state):
        try:
            set_state(queue_root(), state, self.reason.get().strip() or "MANUAL", source_device="LAPTOP")
            self.refresh()
        except Exception as exc:
            messagebox.showerror("자동화 제어 실패", str(exc))

    def resume(self):
        try:
            resume(queue_root(), self.reason.get().strip() or "MANUAL_RESUME")
            self.refresh()
        except Exception as exc:
            messagebox.showerror("자동화 재개 불가", str(exc))

    def recover(self, action):
        try:
            recover_job(self.task_id.get().strip(), action, queue_root(), self.reason.get().strip() or "MANUAL_RECOVERY")
            self.refresh()
        except Exception as exc:
            messagebox.showerror("복구 처리 실패", str(exc))

    def refresh(self):
        text = json.dumps(build_status(), ensure_ascii=False, indent=2)
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)
        self.output.configure(state="disabled")


if __name__ == "__main__":
    OperationsMonitor().mainloop()
