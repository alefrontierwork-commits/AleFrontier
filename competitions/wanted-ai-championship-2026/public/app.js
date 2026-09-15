import { required, questionsByFlag, profile } from "./lib.js";

let diagnostic; let policyQuestions; let dataContract;

function download(name, value) { const url = URL.createObjectURL(new Blob([JSON.stringify(value, null, 2)], { type: "application/json" })); const link = Object.assign(document.createElement("a"), { href: url, download: name }); link.click(); URL.revokeObjectURL(url); }
function show(id) { document.getElementById(id).classList.remove("hidden"); }
function hide(id) { document.getElementById(id).classList.add("hidden"); }

const STATUS = {
  empty_input: {
    heading: "No file selected",
    action: "Choose a CSV file first, then click “Profile CSV locally” again.",
  },
  no_results: {
    heading: "No results to profile",
    action: "Add a header row plus at least one order row (with OrderID, OrderDate, Status, Quantity, UnitPrice), then upload again.",
  },
  processing_failure: {
    heading: "Could not process this CSV",
    action: "Check that every required column is present and that quoted values are closed correctly, then try again.",
  },
};

function showStatus(kind, message) {
  const info = STATUS[kind] ?? STATUS.processing_failure;
  document.getElementById("status-heading").textContent = info.heading;
  document.getElementById("status-message").textContent = message;
  document.getElementById("status-action").textContent = `Next step: ${info.action}`;
  document.getElementById("status-panel").className = `card status-${kind}`;
  show("status-panel");
}

function resetDownstream() {
  policyQuestions = undefined; dataContract = undefined;
  hide("policy-panel"); hide("contract-panel");
}

document.getElementById("profile").addEventListener("click", async () => {
  hide("status-panel");
  resetDownstream();
  hide("diagnostic-panel");
  try {
    const file = document.getElementById("csv-file").files[0];
    if (!file) throw new ProfileError("empty_input", "No CSV file was chosen.");
    diagnostic = profile(await file.text());
    document.getElementById("decision").textContent = `Decision: ${diagnostic.decision}`;
    document.getElementById("decision").className = `decision-${diagnostic.decision.toLowerCase()}`;
    document.getElementById("diagnostic").textContent = JSON.stringify(diagnostic, null, 2);
    show("diagnostic-panel");
  }
  catch (error) { showStatus(error.kind ?? "processing_failure", error.message); }
});
document.getElementById("explain").addEventListener("click", async () => {
  const explanation = document.getElementById("explanation");
  explanation.textContent = "Asking the AI adapter…";
  try {
    const agentInput = { schema_version: 1, purpose: document.getElementById("purpose").value, columns: required, diagnostic, instruction: "Ask only policy questions required by risk_flags; do not invent corrections." };
    const response = await fetch("/api/explain", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(agentInput) });
    const body = await response.json();
    if (!response.ok) throw new Error(body.error || "AI adapter request failed");
    explanation.textContent = body.explanation;
  } catch (error) { explanation.textContent = `AI explanation unavailable: ${error.message}`; }
});
document.getElementById("questions").addEventListener("click", () => { policyQuestions = diagnostic.risk_flags.filter((flag) => questionsByFlag[flag]).map((flag) => ({ id: questionsByFlag[flag][0], prompt: questionsByFlag[flag][1], risk_flag: flag })); const form = document.getElementById("policy-form"); form.replaceChildren(); for (const question of policyQuestions) { const label = document.createElement("label"); label.htmlFor = question.id; label.textContent = question.prompt; const input = document.createElement("input"); input.id = question.id; input.value = "UNKNOWN"; form.append(label, input); } show("policy-panel"); });
document.getElementById("contract").addEventListener("click", () => { const answers = Object.fromEntries(policyQuestions.map((question) => [question.id, document.getElementById(question.id).value.trim() || "UNKNOWN"])); const unknown = policyQuestions.filter((question) => answers[question.id] === "UNKNOWN").map((question) => question.risk_flag); dataContract = { schema_version: 1, purpose: document.getElementById("purpose").value, decision: unknown.length ? "REVIEW" : diagnostic.decision, required_fields: required, policy_answers: answers, unknown_risk_flags: unknown, evidence: { diagnostic_decision: diagnostic.decision, raw_rows_transmitted: false } }; document.getElementById("contract-output").textContent = JSON.stringify(dataContract, null, 2); show("contract-panel"); });
document.getElementById("download-diagnostic").addEventListener("click", () => download("schemalens-diagnostic.json", diagnostic));
document.getElementById("download-contract").addEventListener("click", () => download("schemalens-order-import-contract.json", dataContract));
