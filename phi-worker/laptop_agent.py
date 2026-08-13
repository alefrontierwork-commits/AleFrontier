"""Minimal laptop CEO/Sales/Operations agent with local draft storage."""
import json, os, threading, tkinter as tk
from datetime import datetime, timezone
from pathlib import Path
from tkinter import messagebox, ttk
from urllib.request import Request, urlopen

DATA_FILE = Path(os.getenv("ALEFRONTIER_AGENT_DATA", Path.home() / "AleFrontier" / "agent_records.json"))
ROUTER_URL = os.getenv("ALEFRONTIER_ROUTER_URL", "https://100.97.15.106:8080/analyze")
TOKEN = os.getenv("ROUTER_API_TOKEN")
TASKS = {"리드 기록":"CRM에 새 리드와 다음 행동을 기록해줘.","상담 요약":"상담 내용을 요약하고 후속 행동을 만들어줘.","메시지 초안":"고객에게 보낼 개인화 메시지 초안을 작성해줘.","요구사항 정리":"고객 요구사항을 입력, 출력, 규칙, 예외로 구조화해줘.","주간 보고서":"매출, 파이프라인, 전환율 관점에서 요약 보고서를 작성해줘."}

def recommend_tasks():
    """Recommend the next human-approved work from local records."""
    records = json.loads(DATA_FILE.read_text(encoding="utf-8")) if DATA_FILE.exists() else []
    if not records:
        return ["첫 리드 후보를 등록하세요.", "고객 상담 내용을 붙여 넣고 상담 요약을 생성하세요.", "이번 주 영업 목표와 타깃 업종을 정하세요."]
    pending = [r for r in records if r.get("status") == "DRAFT"]
    recommendations = []
    for record in pending[-10:]:
        task = record.get("task", "업무")
        if task == "리드 기록": recommendations.append("새 리드의 적합성을 확인하고 연락 대상을 승인하세요.")
        elif task == "상담 요약": recommendations.append("상담 요약의 예산·결정권자·다음 행동을 검토하세요.")
        elif task == "메시지 초안": recommendations.append("개인화 메시지를 검토한 뒤 발송 여부를 승인하세요.")
        elif task == "요구사항 정리": recommendations.append("요구사항의 성공 기준과 예외 조건을 고객에게 확인하세요.")
        else: recommendations.append(f"'{task}' 결과를 검토하고 다음 영업 행동을 결정하세요.")
    if len(pending) >= 3: recommendations.insert(0, "승인 대기 초안이 3건 이상입니다. 먼저 초안을 검토하세요.")
    return list(dict.fromkeys(recommendations))[:5]

def save_record(role, task, text, result):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    records = json.loads(DATA_FILE.read_text(encoding="utf-8")) if DATA_FILE.exists() else []
    records.append({"created_at":datetime.now(timezone.utc).isoformat(),"role":role,"task":task,"input":text,"result":result,"status":"DRAFT"})
    DATA_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")

class LaptopAgent(tk.Tk):
    def __init__(self):
        super().__init__(); self.title("AleFrontier · 노트북 CEO/Sales/Operations AI"); self.geometry("900x700")
        self.role=tk.StringVar(value="Sales"); self.task=tk.StringVar(value=next(iter(TASKS))); self.status=tk.StringVar(value="승인 대기 모드"); self.build()
    def build(self):
        f=ttk.Frame(self,padding=14); f.pack(fill="both",expand=True); f.columnconfigure(1,weight=1); f.rowconfigure(3,weight=1); f.rowconfigure(5,weight=1)
        ttk.Label(f,text="역할").grid(row=0,column=0,sticky="w"); ttk.Combobox(f,textvariable=self.role,values=("CEO","Sales","Operations"),state="readonly").grid(row=0,column=1,sticky="w")
        ttk.Label(f,text="작업").grid(row=1,column=0,sticky="w",pady=6); ttk.Combobox(f,textvariable=self.task,values=tuple(TASKS),state="readonly").grid(row=1,column=1,sticky="ew",pady=6)
        ttk.Label(f,text="입력").grid(row=2,column=0,sticky="nw"); self.input=tk.Text(f,height=12,wrap="word"); self.input.grid(row=2,column=1,rowspan=2,sticky="nsew")
        buttons=ttk.Frame(f); buttons.grid(row=4,column=1,sticky="e",pady=8); ttk.Button(buttons,text="다음 업무 추천",command=self.recommend).pack(side="left",padx=4); ttk.Button(buttons,text="실행",command=self.run).pack(side="left")
        ttk.Label(f,text="결과 / 초안").grid(row=5,column=0,sticky="nw")
        self.output=tk.Text(f,height=14,wrap="word",state="disabled"); self.output.grid(row=5,column=1,sticky="nsew"); ttk.Label(f,textvariable=self.status).grid(row=6,column=1,sticky="w",pady=6)
    def run(self):
        text=self.input.get("1.0","end-1c").strip()
        if not text: return messagebox.showwarning("입력 필요","상담 내용이나 업무 내용을 입력하세요.")
        if not TOKEN: return messagebox.showerror("토큰 없음","ROUTER_API_TOKEN을 설정한 뒤 실행하세요.")
        self.status.set("보안 검토 중..."); threading.Thread(target=self.request,args=(text,),daemon=True).start()
    def recommend(self):
        self.show("\n".join(f"{i}. {item}" for i, item in enumerate(recommend_tasks(), 1)), "추천 완료 · 사람 승인 필요")
    def request(self,text):
        try:
            prompt=f"역할: {self.role.get()}\n작업: {TASKS[self.task.get()]}\n자료:\n{text}"; data=json.dumps({"text":prompt,"security_level":"INTERNAL"}).encode()
            req=Request(ROUTER_URL,data=data,headers={"Content-Type":"application/json","Authorization":f"Bearer {TOKEN}"},method="POST")
            with urlopen(req,timeout=150) as r: result=json.loads(r.read().decode())
            save_record(self.role.get(),self.task.get(),text,result); self.after(0,self.show,json.dumps(result,ensure_ascii=False,indent=2),"완료 · DRAFT 저장")
        except Exception as exc: self.after(0,self.show,f"오류: {type(exc).__name__}","실패")
    def show(self,text,status):
        self.output.configure(state="normal"); self.output.delete("1.0","end"); self.output.insert("1.0",text); self.output.configure(state="disabled"); self.status.set(status)
if __name__ == "__main__": LaptopAgent().mainloop()
