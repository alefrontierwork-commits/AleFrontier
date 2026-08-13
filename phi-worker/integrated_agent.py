"""Unified local laptop agent: jobs, mail body analysis, and gated reviews."""
import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from job_agent_gui import mask_sensitive, phi_job_analysis
from job_recommendation import ingest_job, ingest_user_submission, score_job
from mail_readonly import ingest_mail, build_analysis_input
from gmail_sync import analyze_mail_with_phi, classify_stage, import_gmail_results, recommend_next_action
from review_pipeline import ReviewCase, Status, load_review_case, request_claude_review, request_claude_verification, request_codex_review, save_phi_learning_case, save_review_case


class IntegratedAgent(tk.Tk):
    def __init__(self):
        super().__init__(); self.title("AleFrontier · 노트북 에이전트"); self.geometry("1000x760")
        self.case = load_review_case("case-local-001"); self.latest_phi = None; self._build()

    def _build(self):
        tabs = ttk.Notebook(self); tabs.pack(fill="both", expand=True, padx=10, pady=10)
        self.job_tab = ttk.Frame(tabs, padding=12); self.mail_tab = ttk.Frame(tabs, padding=12); self.review_tab = ttk.Frame(tabs, padding=12)
        tabs.add(self.job_tab, text="외주 일감"); tabs.add(self.mail_tab, text="Gmail 문의"); tabs.add(self.review_tab, text="검수·학습")
        self._build_job(); self._build_mail(); self._build_review()

    def _build_job(self):
        f = self.job_tab; f.columnconfigure(1, weight=1); f.rowconfigure(3, weight=1); f.rowconfigure(6, weight=1)
        self.job_vars = {key: tk.StringVar() for key in ("title", "url", "budget", "deadline", "skills", "rating")}
        for row, (label, key) in enumerate((("제목", "title"), ("Upwork 링크", "url"), ("예산", "budget"), ("마감일(일)", "deadline"), ("기술(쉼표)", "skills"), ("고객 평점", "rating"))):
            ttk.Label(f, text=label).grid(row=row, column=0, sticky="w", pady=3); ttk.Entry(f, textvariable=self.job_vars[key]).grid(row=row, column=1, sticky="ew", pady=3)
        ttk.Label(f, text="설명").grid(row=6, column=0, sticky="nw"); self.job_text = tk.Text(f, height=9); self.job_text.grid(row=6, column=1, sticky="nsew")
        ttk.Button(f, text="일감 분석", command=self.analyze_job).grid(row=7, column=1, sticky="e", pady=8)
        self.job_output = tk.Text(f, height=12, state="disabled"); self.job_output.grid(row=8, column=1, sticky="nsew")

    def analyze_job(self):
        try:
            v = self.job_vars; description = self.job_text.get("1.0", "end-1c").strip()
            submitted = ingest_user_submission(description, v["url"].get().strip() or None)
            job = ingest_job({"job_id": "user-submitted", "platform": "Upwork", "title": v["title"].get(), "description": description, "budget": float(v["budget"].get()) if v["budget"].get() else None, "deadline_days": int(v["deadline"].get()) if v["deadline"].get() else None, "skills": [x.strip() for x in v["skills"].get().split(",") if x.strip()], "client_rating": float(v["rating"].get()) if v["rating"].get() else None})
            result = {"source": submitted, "score": score_job(job), "phi": phi_job_analysis(job), "human_only": True}
            self.latest_phi = {"source": "upwork_user_submission", "analysis": result["phi"], "score": result["score"]}
            self._show(self.job_output, result)
        except Exception as exc: messagebox.showerror("일감 분석 실패", str(exc))

    def _build_mail(self):
        f = self.mail_tab; f.columnconfigure(1, weight=1); f.rowconfigure(4, weight=1)
        self.mail_vars = {key: tk.StringVar() for key in ("message_id", "sender", "subject")}
        for row, key in enumerate(("message_id", "sender", "subject")):
            ttk.Label(f, text=key).grid(row=row, column=0, sticky="w", pady=3); ttk.Entry(f, textvariable=self.mail_vars[key]).grid(row=row, column=1, sticky="ew", pady=3)
        ttk.Label(f, text="본문").grid(row=3, column=0, sticky="nw"); self.mail_text = tk.Text(f, height=12); self.mail_text.grid(row=3, column=1, sticky="nsew")
        buttons = ttk.Frame(f); buttons.grid(row=4, column=1, sticky="e", pady=8)
        ttk.Button(buttons, text="Gmail 결과 가져오기", command=self.import_mail_results).pack(side="left", padx=3)
        ttk.Button(buttons, text="문의 분석", command=self.analyze_mail).pack(side="left", padx=3)
        self.mail_output = tk.Text(f, height=12, state="disabled"); self.mail_output.grid(row=5, column=1, sticky="nsew")

    def analyze_mail(self):
        try:
            v = self.mail_vars; mail = ingest_mail({"message_id": v["message_id"].get(), "sender": v["sender"].get(), "subject": v["subject"].get(), "body": self.mail_text.get("1.0", "end-1c"), "attachments": []})
            # The current Router/Phi integration can be added here without exposing raw attachments.
            result = {"mail": mail, "phi_input": mask_sensitive(build_analysis_input(mail)), "next": "Phi 분석 후 10단계 분류와 다음 업무 추천"}
            self.latest_phi = {"source": "gmail_body", "analysis": result, "stage": "접촉·상담"}
            self._show(self.mail_output, result)
        except Exception as exc: messagebox.showerror("메일 분석 실패", str(exc))

    def import_mail_results(self):
        source = filedialog.askopenfilename(filetypes=(("JSON", "*.json"), ("All files", "*.*")))
        if not source: return
        try:
            with open(source, encoding="utf-8") as stream: records = import_gmail_results(json.load(stream))
            if not records: raise ValueError("가져온 Gmail 메일이 없습니다.")
            item = records[0]["mail"]
            self.mail_vars["message_id"].set(item["message_id"]); self.mail_vars["sender"].set(item["sender"]); self.mail_vars["subject"].set(item["subject"])
            self.mail_text.delete("1.0", "end"); self.mail_text.insert("1.0", item["body"])
            phi_result = analyze_mail_with_phi(records[0], os.getenv("ROUTER_API_TOKEN"))
            phi_result["classification"] = classify_stage(phi_result, item["body"])
            self.latest_phi = {"source": "gmail_body", "analysis": phi_result, "stage": phi_result["classification"]["stage"]}
            self._show(self.mail_output, {"imported": len(records), "phi": phi_result, "recommendation": recommend_next_action(phi_result), "attachment_review_required": any(x["mail"]["requires_human_attachment_review"] for x in records)})
        except Exception as exc: messagebox.showerror("Gmail 가져오기 실패", str(exc))

    def _build_review(self):
        f = self.review_tab; f.columnconfigure(1, weight=1); f.rowconfigure(2, weight=1)
        ttk.Label(f, text="현재 상태").grid(row=0, column=0, sticky="w"); self.review_status = tk.StringVar(value="검수 케이스 없음"); ttk.Label(f, textvariable=self.review_status).grid(row=0, column=1, sticky="w")
        buttons = ttk.Frame(f); buttons.grid(row=1, column=1, sticky="w", pady=8)
        ttk.Button(buttons, text="Phi 결과로 시작", command=self.start_review).pack(side="left", padx=3); ttk.Button(buttons, text="Codex 검수 요청", command=lambda: self.advance("codex")).pack(side="left", padx=3); ttk.Button(buttons, text="결과 통합", command=lambda: self.advance("integrate")).pack(side="left", padx=3); ttk.Button(buttons, text="Claude 검수 요청", command=lambda: self.advance("claude")).pack(side="left", padx=3); ttk.Button(buttons, text="내 승인", command=lambda: self.advance("approve")).pack(side="left", padx=3); ttk.Button(buttons, text="보류", command=lambda: self.advance("defer")).pack(side="left", padx=3); ttk.Button(buttons, text="Claude 무결점", command=lambda: self.advance("verify")).pack(side="left", padx=3); ttk.Button(buttons, text="Phi 학습 준비", command=lambda: self.advance("learn")).pack(side="left", padx=3); ttk.Button(buttons, text="완료", command=lambda: self.advance("complete")).pack(side="left", padx=3)
        self.review_output = tk.Text(f, height=20, state="disabled"); self.review_output.grid(row=2, column=1, sticky="nsew")

    def start_review(self):
        if not self.latest_phi:
            return messagebox.showwarning("Phi 결과 없음", "먼저 외주 일감 또는 Gmail 문의를 분석하세요.")
        self.case = ReviewCase("case-local-001", {"source": self.latest_phi["source"]}, self.latest_phi["analysis"])
        save_review_case(self.case)
        self._refresh_review()

    def advance(self, action):
        if not self.case: return messagebox.showwarning("검수 케이스 없음", "먼저 Phi 결과로 시작하세요.")
        try:
            if action == "codex":
                review = request_codex_review(self.case)
                if review.get("status") != "REVIEWED": raise RuntimeError(json.dumps(review, ensure_ascii=False))
                self.case.add_codex_review(review)
            elif action == "integrate":
                findings = self.case.codex_review.get("findings", []) if self.case.codex_review else []
                improvements = self.case.codex_review.get("improvements", []) if self.case.codex_review else []
                self.case.integrate({"phi_result": self.case.phi_result, "codex_findings": findings, "improvements": improvements, "integration_status": "READY_FOR_CLAUDE"})
            elif action == "claude":
                review = request_claude_review(self.case)
                if review.get("status") != "REVIEWED": raise RuntimeError(json.dumps(review, ensure_ascii=False))
                self.case.add_claude_review(review)
            elif action == "approve": self.case.approve(True, "user approved")
            elif action == "defer": self.case.defer("user deferred")
            elif action == "verify":
                verification = request_claude_verification(self.case)
                if verification.get("status") != "REVIEWED": raise RuntimeError(json.dumps(verification, ensure_ascii=False))
                self.case.verify_with_claude(verification)
            elif action == "learn":
                self.case.sanitize_for_phi(); self.case.mark_phi_learning_ready(); path = save_phi_learning_case(self.case)
                self.review_status.set(f"{self.case.status.value} · 저장: {path}")
            elif action == "complete": self.case.complete("user completed")
            save_review_case(self.case)
            self._refresh_review()
        except Exception as exc: messagebox.showerror("순서 오류", str(exc))

    def _refresh_review(self):
        self.review_status.set(self.case.status.value if self.case else "검수 케이스 없음"); self._show(self.review_output, {"status": self.case.status.value, "history": self.case.history})

    @staticmethod
    def _show(widget, value):
        widget.configure(state="normal"); widget.delete("1.0", "end"); widget.insert("1.0", json.dumps(value, ensure_ascii=False, indent=2)); widget.configure(state="disabled")


if __name__ == "__main__": IntegratedAgent().mainloop()
