"""Laptop read-only job recommendation screen."""
import json
import os
import re
import tkinter as tk
from tkinter import messagebox, ttk
from urllib.request import Request, urlopen

from job_recommendation import ingest_job, score_job, ingest_user_submission

ROUTER_URL = os.getenv("ALEFRONTIER_ROUTER_URL", "https://100.97.15.106:8080/analyze")
ROUTER_TOKEN = os.getenv("ROUTER_API_TOKEN")


def mask_sensitive(text: str) -> str:
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]", text)
    text = re.sub(r"(?<!\d)(?:\+?\d[\d ()-]{7,}\d)(?!\d)", "[PHONE]", text)
    text = re.sub(r"(?:password|passwd|api[_ -]?key|secret|token)\s*[:=]\s*\S+", r"\1=[REDACTED]", text, flags=re.I)
    text = re.sub(r"(?:담당자|이름|성명)\s*[:=]\s*[^,\n]+", r"\1=[PERSON]", text)
    return text


def phi_job_analysis(job: dict) -> dict:
    if not ROUTER_TOKEN:
        return {"status": "RULE_ONLY", "analysis": {"difficulty": "확인 필요", "requirements_clarity": "확인 필요", "hidden_risks": ["Phi 연결 전"]}}
    safe_text = mask_sensitive(f"Title: {job['title']}\nDescription: {job['description']}\nSkills: {', '.join(job.get('skills', ())) }")
    prompt = "Analyze this user-provided freelance job. Return JSON only with fields: difficulty, requirements_clarity, required_skills, client_intent, hidden_risks, estimated_scope, clarification_questions. Do not infer personal data.\n" + safe_text
    request = Request(ROUTER_URL, data=json.dumps({"text": prompt, "security_level": "PUBLIC"}).encode(), headers={"Content-Type": "application/json", "Authorization": f"Bearer {ROUTER_TOKEN}"}, method="POST")
    with urlopen(request, timeout=120) as response:
        return json.loads(response.read().decode())


class JobAgentGUI(tk.Tk):
    def __init__(self):
        super().__init__(); self.title("AleFrontier · 외주 일감 추천"); self.geometry("920x760")
        self.vars = {name: tk.StringVar() for name in ("title", "url", "budget", "deadline", "skills", "rating")}; self.build()

    def build(self):
        frame = ttk.Frame(self, padding=14); frame.pack(fill="both", expand=True); frame.columnconfigure(1, weight=1); frame.rowconfigure(3, weight=1); frame.rowconfigure(8, weight=1)
        labels = (("일감 제목", "title"), ("Upwork 링크", "url"), ("예산", "budget"), ("마감일(일)", "deadline"), ("필요한 기술(쉼표)", "skills"), ("고객 평점", "rating"))
        for row, (label, key) in enumerate(labels):
            ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w", pady=3); ttk.Entry(frame, textvariable=self.vars[key]).grid(row=row, column=1, sticky="ew", pady=3)
        ttk.Label(frame, text="일감 설명").grid(row=6, column=0, sticky="nw", pady=3); self.description = tk.Text(frame, height=10, wrap="word"); self.description.grid(row=6, column=1, sticky="nsew", pady=3)
        ttk.Button(frame, text="일감 분석", command=self.analyze).grid(row=7, column=1, sticky="e", pady=8)
        ttk.Label(frame, text="추천 결과").grid(row=8, column=0, sticky="nw"); self.output = tk.Text(frame, height=16, wrap="word", state="disabled"); self.output.grid(row=8, column=1, sticky="nsew")

    def analyze(self):
        try:
            title = self.vars["title"].get().strip(); description = self.description.get("1.0", "end-1c").strip(); url = self.vars["url"].get().strip() or None
            if not title or not description: raise ValueError("일감 제목과 설명은 필수입니다.")
            submitted = ingest_user_submission(description, url)
            job = ingest_job({"job_id": "user-submitted", "platform": "Upwork", "title": title, "description": description, "budget": float(self.vars["budget"].get()) if self.vars["budget"].get() else None, "deadline_days": int(self.vars["deadline"].get()) if self.vars["deadline"].get() else None, "skills": [x.strip() for x in self.vars["skills"].get().split(",") if x.strip()], "client_rating": float(self.vars["rating"].get()) if self.vars["rating"].get() else None})
            score = score_job(job); phi = phi_job_analysis(job)
            result = {"job": submitted, "score": score, "phi_analysis": phi, "notice": "지원서 제출·메시지 발송·계약은 사람이 Upwork에서 직접 진행해야 합니다."}
            self.show(json.dumps(result, ensure_ascii=False, indent=2))
        except Exception as exc: messagebox.showerror("분석 실패", str(exc))

    def show(self, text):
        self.output.configure(state="normal"); self.output.delete("1.0", "end"); self.output.insert("1.0", text); self.output.configure(state="disabled")


if __name__ == "__main__": JobAgentGUI().mainloop()
