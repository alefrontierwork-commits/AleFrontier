"""Small local operations screen. It displays counters, never mail content."""

import json
import tkinter as tk
from tkinter import ttk

from monitor_status import build_status


class OperationsMonitor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AleFrontier Operations Monitor")
        self.geometry("680x440")
        self.output = tk.Text(self, wrap="word", state="disabled")
        self.output.pack(fill="both", expand=True, padx=12, pady=12)
        ttk.Button(self, text="Refresh", command=self.refresh).pack(pady=(0, 12))
        self.refresh()

    def refresh(self):
        text = json.dumps(build_status(), ensure_ascii=False, indent=2)
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)
        self.output.configure(state="disabled")


if __name__ == "__main__":
    OperationsMonitor().mainloop()
