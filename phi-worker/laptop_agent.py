"""Laptop orchestrator: task recommendations and 10-stage review workflow."""
import json
import os
import tkinter as tk
from datetime import datetime, timezone
from pathlib import Path
from tkinter import messagebox, ttk
from urllib.request import Request, urlopen

DATA_FILE = Path(os.getenv("ALEFRONTIER_AGENT_DATA", Path.home() / "AleFrontier" / "agent_records.json"))
SCENARIO_FILE = Path(os.getenv("ALEFRONTIER_SCENARIOS", Path.home() / "AleFrontier" / "scenario_reviews.json"))
STAGES = ["시장 탐색", "리드 확보", "접촉·상담", "제안·계약", "요구사항 확정", "Agent 설계·구축", "테스트·데모", "납품·교육", "운영·개선", "후기·업셀·소개"]
TASKS = {"시장 탐색": "시장 문제와 고객 니즈를 요약하고 조사 결과를 구조화해줘.", "리드 확보": "기업·담당자 정보를 추출하고 적합도와 중복 여부를 분석해줘.", "접촉·상담": "상담 내용을 요약하고 고객 의도와 다음 질문을 구조화해줘.", "제안·계약": "고객 요구사항과 제안 범위를 비교하고 누락·승인 필요 항목을 찾아줘.", "요구사항 확정": "요구사항을 입력·출력·규칙·예외·성공 기준으로 구조화하고 고객 확인 항목을 찾아줘.", "Agent 설계·구축": "확정된 요구사항을 Agent 명세와 구현 작업으로 변환해줘.", "테스트·데모": "테스트와 데모 결과에서 오류·예외·성능 문제와 출시 전 조치를 분석해줘.", "납품·교육": "납품 체크리스트와 교육 대상·사용법·FAQ·검수 항목을 정리해줘.", "운영·개선": "운영 로그와 고객 문의에서 오류·영향·개선안을 분석하고 우선순위를 정해줘.", "후기·업셀·소개": "성과·만족도·추가 니즈를 분석하고 후기 요청·업셀·소개 후보를 정리해줘.", "리드 기록": "CRM에 새 리드와 다음 행동을 기록해줘.", "상담 요약": "상담 내용을 요약하고 후속 행동을 만들어줘.", "메시지 초안": "고객에게 보낼 개인화 메시지 초안을 작성해줘.", "요구사항 정리": "고객 요구사항을 입력, 출력, 규칙, 예외로 구조화해줘.", "주간 보고서": "매출, 파이프라인, 전환율을 요약해줘."}
ROUTER_URL = os.getenv("ALEFRONTIER_ROUTER_URL", "https://100.97.15.106:8080/analyze")
TOKEN = os.getenv("ROUTER_API_TOKEN")
MARKET_FIELDS = ("market", "target_customers", "customer_problem", "current_alternatives", "competitors", "purchase_likelihood", "recommended_product")
LEAD_FIELDS = ("company", "contact", "industry", "company_size", "email", "fit_score", "duplicate_of", "recommended_next_action")
CONTACT_FIELDS = ("summary", "customer_intent", "customer_problem", "budget", "decision_maker", "objections", "next_questions", "follow_up_at", "recommended_next_action")
PROPOSAL_FIELDS = ("customer_requirements", "proposal_scope", "missing_items", "out_of_scope", "price", "schedule", "contract_risks", "approval_items", "recommended_next_action")
REQUIREMENT_FIELDS = ("inputs", "outputs", "rules", "exceptions", "success_criteria", "customer_confirmations", "required_permissions", "open_questions", "recommended_next_action")
AGENT_FIELDS = ("agent_goal", "inputs", "outputs", "tools", "workflow", "decision_rules", "exceptions", "permissions", "human_approval_points", "logging_and_alerts", "pc_ai_tasks", "implementation_tasks", "risk_level")
TEST_FIELDS = ("test_cases", "passed_cases", "failed_cases", "error_types", "edge_cases", "performance", "demo_feedback", "release_blockers", "recommended_fixes", "release_recommendation")
DELIVERY_FIELDS = ("delivery_checklist", "training_audiences", "usage_steps", "faq", "customer_permissions", "acceptance_items", "open_issues", "handover_notes", "recommended_next_action")
OPERATIONS_FIELDS = ("issue_summary", "error_type", "severity", "affected_workflow", "frequency", "root_cause_hypothesis", "customer_impact", "immediate_action", "improvement_plan", "priority", "owner", "recommended_next_action")
GROWTH_FIELDS = ("outcomes", "customer_satisfaction", "testimonial_readiness", "testimonial_request", "upsell_opportunities", "referral_candidates", "evidence", "risks", "recommended_next_action")


def _read(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def _write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def create_scenario_review():
    """Create a review item; no real customer data is included."""
    reviews = _read(SCENARIO_FILE)
    item = {
        "scenario_id": f"scenario-{len(reviews) + 1:03d}",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "stages": STAGES,
        "claude_review": {"status": "PENDING", "findings": [], "suggestions": []},
        "codex_review": {"status": "PENDING", "findings": [], "suggestions": []},
        "final_decision": {"status": "PENDING", "improvements": []},
        "phi_learning": {"status": "WAITING_FOR_APPROVAL"},
    }
    reviews.append(item)
    _write(SCENARIO_FILE, reviews)
    return item


def review_status():
    reviews = _read(SCENARIO_FILE)
    if not reviews:
        return "검수 대기 시나리오가 없습니다."
    item = reviews[-1]
    return (f"시나리오: {item['scenario_id']}\n"
            f"Claude 검수: {item['claude_review']['status']}\n"
            f"Codex 검수: {item['codex_review']['status']}\n"
            f"최종 승인: {item['final_decision']['status']}\n"
            f"Phi 학습: {item['phi_learning']['status']}")


def recommend_tasks():
    records = [r for r in _read(DATA_FILE) if r.get("status") == "DRAFT"]
    if not records:
        return [{"priority": 1, "title": "첫 리드 등록", "reason": "업무 기록이 없습니다.", "next_action": "첫 리드 후보를 등록하세요.", "requires_human_approval": True}]
    recommendations = []
    actions = {"시장 탐색": ("시장·상품 결정", "고객군과 문제를 확인한 뒤 조사 범위와 판매 상품을 승인하세요."), "리드 확보": ("연락 대상 승인", "기업 적합도와 중복 여부를 확인한 뒤 연락 대상을 승인하세요."), "접촉·상담": ("상담 후속 연락", "고객 의도·이의사항·다음 질문을 검토하고 후속 연락을 승인하세요."), "제안·계약": ("제안·계약 검토", "누락 범위·가격·일정·계약 리스크를 검토하고 최종 제안을 승인하세요."), "요구사항 확정": ("요구사항 고객 확인", "입력·출력·규칙·예외·성공 기준과 필요한 권한을 고객에게 확인받으세요."), "Agent 설계·구축": ("Agent 설계 승인", "Agent 명세·권한·위험 수준을 검토하고 PC AI 또는 개발 작업을 승인하세요."), "테스트·데모": ("테스트 결과 검토", "실패 케이스·출시 차단 요인·수정안을 검토하고 재테스트 또는 출시를 승인하세요."), "납품·교육": ("납품·교육 검수", "납품 체크리스트·교육 대상·사용법·권한·고객 검수 항목을 확인하세요."), "운영·개선": ("운영 이슈 대응", "장애 영향·긴급 조치·근본 원인 가설과 개선 우선순위를 검토하세요."), "후기·업셀·소개": ("후기·업셀·소개 검토", "성과 근거와 고객 만족도를 확인한 뒤 후기 요청·추가 제안·소개 요청을 승인하세요."), "리드 기록": ("리드 적합성 확인", "업종·규모를 확인하고 연락 대상을 승인하세요."), "상담 요약": ("상담 후속 확인", "예산·결정권자·다음 행동을 검토하세요."), "메시지 초안": ("메시지 발송 검토", "메시지를 검토한 뒤 발송 여부를 승인하세요."), "요구사항 정리": ("요구사항 확인", "성공 기준과 예외 조건을 확인하세요.")}
    for record in records[-5:]:
        title, next_action = actions.get(record.get("task"), (f"{record.get('task', '업무')} 검토", "결과를 검토하고 다음 행동을 결정하세요."))
        recommendations.append({"priority": len(recommendations) + 1, "title": title, "reason": "승인 대기 업무입니다.", "next_action": next_action, "record_id": record.get("id"), "requires_human_approval": True})
    return recommendations


VALID_WORK_STATUSES = {"DRAFT", "APPROVED", "ON_HOLD", "IN_PROGRESS", "COMPLETED"}


def update_record_status(record_id, status, note=""):
    """Update a local work item; external customer actions remain human-only."""
    if status not in VALID_WORK_STATUSES:
        raise ValueError(f"invalid work status: {status}")
    records = _read(DATA_FILE)
    for record in records:
        if record.get("id") == record_id:
            record["status"] = status
            record["status_note"] = note
            record["updated_at"] = datetime.now(timezone.utc).isoformat()
            _write(DATA_FILE, records)
            return record
    raise KeyError(record_id)


def import_gmail_recommendations(items):
    """Register read-only Gmail recommendations as local approval tasks."""
    records = _read(DATA_FILE)
    known = {record.get("source_message_id") for record in records}
    added = []
    for item in items:
        message_id = item["mail"]["message_id"]
        if message_id in known:
            continue
        recommendation = item["recommendation"]
        record = {
            "id": f"work-{len(records) + 1:05d}",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "role": "Operations",
            "task": recommendation["stage"],
            "status": "DRAFT",
            "source": "GMAIL_READONLY",
            "source_message_id": message_id,
            "input": None,
            "result": {"recommendation": recommendation, "analysis_status": item["analysis"].get("status")},
        }
        records.append(record)
        added.append(record)
    if added:
        _write(DATA_FILE, records)
    return added


def import_job_recommendations(items):
    """Register scored Upwork job-alert candidates as local approval tasks."""
    records = _read(DATA_FILE)
    known = {record.get("source_message_id") for record in records if record.get("source") == "UPWORK_JOB_ALERT_READONLY"}
    added = []
    for item in items:
        dedup_key = f"{item['source_message_id']}:{item['job']['job_id']}"
        if dedup_key in known:
            continue
        score = item["score"]
        record = {
            "id": f"work-{len(records) + 1:05d}",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "role": "Sales",
            "task": f"외주 공고 검토 · {score['recommendation']}",
            "status": "DRAFT",
            "source": "UPWORK_JOB_ALERT_READONLY",
            "source_message_id": dedup_key,
            "input": None,
            "result": {"recommendation": score, "job": item["job"], "source_url": item["source_url"]},
        }
        records.append(record)
        added.append(record)
        known.add(dedup_key)
    if added:
        _write(DATA_FILE, records)
    return added


def save_record(role, task, text, result):
    records = _read(DATA_FILE)
    record = {"id": f"work-{len(records) + 1:05d}", "created_at": datetime.now(timezone.utc).isoformat(), "role": role, "task": task, "status": "DRAFT", "customer": None, "deadline": None, "expected_value": None, "last_contact_at": None, "input": text, "result": result}
    if task == "리드 확보" and isinstance(result, dict): record["lead"] = result.get("lead", {})
    records.append(record)
    _write(DATA_FILE, records)


def structure_market_result(raw):
    """Keep market research fields stable even when Phi returns partial data."""
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    structured = {field: data.get(field) for field in MARKET_FIELDS}
    structured["raw_result"] = raw
    return structured


def structure_lead_result(raw, records):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    lead = {field: data.get(field) for field in LEAD_FIELDS}
    company = str(lead.get("company") or "").strip().lower()
    duplicates = [r for r in records if str(r.get("lead", {}).get("company") or "").strip().lower() == company and company]
    lead["duplicate_of"] = duplicates[0].get("id") if duplicates else lead.get("duplicate_of")
    if lead["fit_score"] is None:
        lead["fit_score"] = 0
    return {"lead": lead, "raw_result": raw}


def structure_contact_result(raw):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    return {"contact": {field: data.get(field) for field in CONTACT_FIELDS}, "raw_result": raw}


def structure_proposal_result(raw):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    return {"proposal": {field: data.get(field) for field in PROPOSAL_FIELDS}, "raw_result": raw}


def structure_requirement_result(raw):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    return {"requirements": {field: data.get(field) for field in REQUIREMENT_FIELDS}, "raw_result": raw}


def structure_agent_result(raw):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    return {"agent_spec": {field: data.get(field) for field in AGENT_FIELDS}, "raw_result": raw}


def structure_test_result(raw):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    return {"test_report": {field: data.get(field) for field in TEST_FIELDS}, "raw_result": raw}


def structure_delivery_result(raw):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    return {"delivery_plan": {field: data.get(field) for field in DELIVERY_FIELDS}, "raw_result": raw}


def structure_operations_result(raw):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    return {"operations_review": {field: data.get(field) for field in OPERATIONS_FIELDS}, "raw_result": raw}


def structure_growth_result(raw):
    data = raw.get("result", raw) if isinstance(raw, dict) else {}
    return {"growth_review": {field: data.get(field) for field in GROWTH_FIELDS}, "raw_result": raw}


class LaptopAgent(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AleFrontier · 노트북 에이전트")
        self.geometry("900x700")
        self.role = tk.StringVar(value="Sales")
        self.task = tk.StringVar(value=next(iter(TASKS)))
        self.status = tk.StringVar(value="사람 승인 대기 모드")
        self._build()

    def _build(self):
        frame = ttk.Frame(self, padding=14); frame.pack(fill="both", expand=True)
        frame.columnconfigure(1, weight=1); frame.rowconfigure(3, weight=1); frame.rowconfigure(5, weight=1)
        ttk.Label(frame, text="역할").grid(row=0, column=0, sticky="w")
        ttk.Combobox(frame, textvariable=self.role, values=("CEO", "Sales", "Operations"), state="readonly").grid(row=0, column=1, sticky="w")
        ttk.Label(frame, text="작업").grid(row=1, column=0, sticky="w", pady=6)
        ttk.Combobox(frame, textvariable=self.task, values=tuple(TASKS), state="readonly").grid(row=1, column=1, sticky="ew", pady=6)
        ttk.Label(frame, text="입력").grid(row=2, column=0, sticky="nw")
        self.input = tk.Text(frame, height=12, wrap="word"); self.input.grid(row=2, column=1, rowspan=2, sticky="nsew")
        buttons = ttk.Frame(frame); buttons.grid(row=4, column=1, sticky="e", pady=8)
        ttk.Button(buttons, text="다음 업무 추천", command=self.recommend).pack(side="left", padx=3)
        ttk.Button(buttons, text="10단계 검수 등록", command=self.register_scenario).pack(side="left", padx=3)
        ttk.Button(buttons, text="검수 상태", command=lambda: self.show(review_status(), "검수 상태")).pack(side="left", padx=3)
        ttk.Button(buttons, text="Phi 실행", command=self.run).pack(side="left", padx=3)
        ttk.Label(frame, text="결과").grid(row=5, column=0, sticky="nw")
        self.output = tk.Text(frame, height=14, wrap="word", state="disabled"); self.output.grid(row=5, column=1, sticky="nsew")
        ttk.Label(frame, textvariable=self.status).grid(row=6, column=1, sticky="w", pady=6)

    def recommend(self):
        items = recommend_tasks()
        text = "\n\n".join(f"{x['priority']}. {x['title']}\n이유: {x['reason']}\n다음 행동: {x['next_action']}\n승인 필요: 예" for x in items)
        self.show(text, "추천 완료 · 사람 승인 필요")

    def register_scenario(self):
        item = create_scenario_review()
        self.show(f"10단계 시나리오 등록 완료\nID: {item['scenario_id']}\n\nClaude 1차 검수 대기\nCodex 2차 검수 대기\nPhi 학습: 최종 승인 대기", "시나리오 등록 완료")

    def run(self):
        text = self.input.get("1.0", "end-1c").strip()
        if not text: return messagebox.showwarning("입력 필요", "분석할 업무 내용을 입력하세요.")
        if not TOKEN: return messagebox.showerror("토큰 없음", "ROUTER_API_TOKEN을 설정하세요.")
        try:
            fields = MARKET_FIELDS if self.task.get() == "시장 탐색" else LEAD_FIELDS if self.task.get() == "리드 확보" else CONTACT_FIELDS if self.task.get() == "접촉·상담" else PROPOSAL_FIELDS if self.task.get() == "제안·계약" else REQUIREMENT_FIELDS if self.task.get() == "요구사항 확정" else AGENT_FIELDS if self.task.get() == "Agent 설계·구축" else TEST_FIELDS if self.task.get() == "테스트·데모" else DELIVERY_FIELDS if self.task.get() == "납품·교육" else OPERATIONS_FIELDS if self.task.get() == "운영·개선" else GROWTH_FIELDS if self.task.get() == "후기·업셀·소개" else ("summary", "next_action")
            prompt = f"작업: {TASKS[self.task.get()]}\n반드시 다음 JSON 필드를 포함해줘: {', '.join(fields)}\n자료:\n{text}"
            request = Request(ROUTER_URL, data=json.dumps({"text": prompt, "security_level": "INTERNAL"}).encode(), headers={"Content-Type": "application/json", "Authorization": f"Bearer {TOKEN}"}, method="POST")
            with urlopen(request, timeout=150) as response: result = json.loads(response.read().decode())
            if self.task.get() == "시장 탐색": result = structure_market_result(result)
            if self.task.get() == "리드 확보": result = structure_lead_result(result, _read(DATA_FILE))
            if self.task.get() == "접촉·상담": result = structure_contact_result(result)
            if self.task.get() == "제안·계약": result = structure_proposal_result(result)
            if self.task.get() == "요구사항 확정": result = structure_requirement_result(result)
            if self.task.get() == "Agent 설계·구축": result = structure_agent_result(result)
            if self.task.get() == "테스트·데모": result = structure_test_result(result)
            if self.task.get() == "납품·교육": result = structure_delivery_result(result)
            if self.task.get() == "운영·개선": result = structure_operations_result(result)
            if self.task.get() == "후기·업셀·소개": result = structure_growth_result(result)
            save_record(self.role.get(), self.task.get(), text, result)
            self.show(json.dumps(result, ensure_ascii=False, indent=2), "완료 · 구조화 결과 저장")
        except Exception as exc:
            self.show(f"오류: {type(exc).__name__}", "실패 · 사람 검토 필요")

    def show(self, text, status):
        self.output.configure(state="normal"); self.output.delete("1.0", "end"); self.output.insert("1.0", text); self.output.configure(state="disabled"); self.status.set(status)


if __name__ == "__main__":
    LaptopAgent().mainloop()
