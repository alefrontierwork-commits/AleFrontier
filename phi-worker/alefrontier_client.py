"""Tkinter client for sending vetted requests to AleFrontier Router.

It never stores tokens.  It reads ROUTER_API_TOKEN from the current process
environment, so start it from a PowerShell session that loads the user value.
"""

import json
import os
import ssl
import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


DEFAULT_URL = os.getenv("ALEFRONTIER_ROUTER_URL", "https://100.97.15.106:8080/analyze")
DEFAULT_CA = os.getenv("ALEFRONTIER_ROUTER_CA", r"C:\AleFrontier\phi-worker\certs-v3\ca\ca.cert.pem")
LEVELS = ("PUBLIC", "INTERNAL", "CONFIDENTIAL", "SECRET")


class AleFrontierClient(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AleFrontier Client")
        self.minsize(760, 560)
        self.url = tk.StringVar(value=DEFAULT_URL)
        self.ca_path = tk.StringVar(value=DEFAULT_CA)
        self.level = tk.StringVar(value="INTERNAL")
        self.status = tk.StringVar(value="Ready")
        self._build()

    def _build(self):
        frame = ttk.Frame(self, padding=14)
        frame.grid(sticky="nsew")
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)
        frame.rowconfigure(3, weight=1)

        ttk.Label(frame, text="Router URL").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=3)
        ttk.Entry(frame, textvariable=self.url).grid(row=0, column=1, sticky="ew", pady=3)
        ttk.Label(frame, text="CA certificate").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=3)
        ttk.Entry(frame, textvariable=self.ca_path).grid(row=1, column=1, sticky="ew", pady=3)
        ttk.Label(frame, text="Security level").grid(row=2, column=0, sticky="w", padx=(0, 8), pady=3)
        ttk.Combobox(frame, textvariable=self.level, values=LEVELS, state="readonly", width=18).grid(row=2, column=1, sticky="w", pady=3)

        ttk.Label(frame, text="Request").grid(row=3, column=0, sticky="nw", padx=(0, 8), pady=(10, 3))
        self.request_text = tk.Text(frame, height=12, wrap="word")
        self.request_text.grid(row=3, column=1, sticky="nsew", pady=(10, 3))
        ttk.Button(frame, text="Send request", command=self.submit).grid(row=4, column=1, sticky="e", pady=(8, 3))

        ttk.Label(frame, text="Result").grid(row=5, column=0, sticky="nw", padx=(0, 8), pady=(10, 3))
        self.result_text = tk.Text(frame, height=12, wrap="word", state="disabled")
        self.result_text.grid(row=5, column=1, sticky="nsew", pady=(10, 3))
        ttk.Label(frame, textvariable=self.status).grid(row=6, column=1, sticky="w", pady=(8, 0))

    def submit(self):
        text = self.request_text.get("1.0", "end-1c").strip()
        if not text:
            messagebox.showwarning("Request required", "Enter a request before sending.")
            return
        if not os.getenv("ROUTER_API_TOKEN"):
            messagebox.showerror("Token unavailable", "ROUTER_API_TOKEN is not available to this client process.")
            return
        self.status.set("Sending securely…")
        threading.Thread(target=self._send, args=(text, self.level.get()), daemon=True).start()

    def _send(self, text, level):
        try:
            ca_path = Path(self.ca_path.get())
            if not ca_path.is_file():
                raise FileNotFoundError("CA certificate was not found")
            payload = json.dumps({"text": text, "security_level": level}).encode("utf-8")
            request = Request(
                self.url.get(), data=payload,
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {os.environ['ROUTER_API_TOKEN']}"},
                method="POST",
            )
            context = ssl.create_default_context(cafile=str(ca_path))
            with urlopen(request, context=context, timeout=150) as response:
                result = json.loads(response.read().decode("utf-8"))
            self.after(0, self._show_result, json.dumps(result, indent=2, ensure_ascii=False), "Completed")
        except HTTPError as exc:
            self.after(0, self._show_result, f"Request rejected: HTTP {exc.code}", "Request rejected")
        except (URLError, OSError, ValueError, json.JSONDecodeError) as exc:
            self.after(0, self._show_result, f"Connection failed: {type(exc).__name__}", "Connection failed")

    def _show_result(self, text, status):
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", text)
        self.result_text.configure(state="disabled")
        self.status.set(status)


if __name__ == "__main__":
    AleFrontierClient().mainloop()

