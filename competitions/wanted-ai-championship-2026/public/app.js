const required = ["OrderID", "OrderDate", "Status", "Quantity", "UnitPrice"];
const questionsByFlag = {
  CANCELLATION_POLICY_REQUIRED: ["cancelled_status", "How should cancelled orders affect KPIs?"],
  DATE_POLICY_REQUIRED: ["date_format", "Which date format should this import require?"],
  QUANTITY_POLICY_REQUIRED: ["nonpositive_quantity", "How should non-positive quantities be treated?"],
  PRICE_POLICY_REQUIRED: ["nonpositive_price", "How should non-positive prices be treated?"],
  DUPLICATE_ORDER_ID: ["duplicate_order_id", "What is the authoritative rule for duplicate OrderIDs?"],
  MISSING_REQUIRED_FIELD: ["missing_required_field", "Should records missing required fields be rejected?"],
};
let diagnostic; let policyQuestions; let dataContract;

function csvRows(text) {
  const rows = []; let row = []; let cell = ""; let quoted = false;
  for (let index = 0; index < text.length; index += 1) {
    const char = text[index];
    if (char === '"' && quoted && text[index + 1] === '"') { cell += char; index += 1; }
    else if (char === '"') quoted = !quoted;
    else if (char === "," && !quoted) { row.push(cell.trim()); cell = ""; }
    else if ((char === "\n" || char === "\r") && !quoted) { if (char === "\r" && text[index + 1] === "\n") index += 1; row.push(cell.trim()); if (row.some(Boolean)) rows.push(row); row = []; cell = ""; }
    else cell += char;
  }
  if (quoted) throw new Error("CSV has an unclosed quoted value.");
  row.push(cell.trim()); if (row.some(Boolean)) rows.push(row);
  return rows;
}

function dateKind(value) { return /^\d{4}-\d{2}-\d{2}$/.test(value) ? "ISO" : /^\d{2}\/\d{2}\/\d{4}$/.test(value) ? "SLASH" : "INVALID"; }

function profile(text) {
  const rows = csvRows(text); if (rows.length < 2) throw new Error("CSV needs a header and at least one order row.");
  const headers = rows.shift(); const indexes = Object.fromEntries(required.map((name) => [name, headers.indexOf(name)]));
  if (Object.values(indexes).some((index) => index < 0)) throw new Error(`Missing required columns: ${required.filter((name) => indexes[name] < 0).join(", ")}`);
  let missing = 0, cancelled = 0, quantities = 0, prices = 0; const ids = new Map(); const dateKinds = new Set();
  for (const row of rows) {
    const value = (name) => row[indexes[name]] ?? "";
    if (required.some((name) => value(name) === "")) missing += 1;
    const id = value("OrderID"); if (id) ids.set(id, (ids.get(id) ?? 0) + 1);
    dateKinds.add(dateKind(value("OrderDate"))); cancelled += value("Status") === "Cancelled";
    if (!(Number(value("Quantity")) > 0)) quantities += 1; if (!(Number(value("UnitPrice")) > 0)) prices += 1;
  }
  const duplicates = [...ids.values()].reduce((sum, count) => sum + Math.max(0, count - 1), 0);
  const mixed = Number(dateKinds.size > 1 || dateKinds.has("INVALID")); const flags = [];
  if (missing) flags.push("MISSING_REQUIRED_FIELD"); if (duplicates) flags.push("DUPLICATE_ORDER_ID"); if (cancelled) flags.push("CANCELLATION_POLICY_REQUIRED"); if (mixed) flags.push("DATE_POLICY_REQUIRED"); if (quantities) flags.push("QUANTITY_POLICY_REQUIRED"); if (prices) flags.push("PRICE_POLICY_REQUIRED");
  return { schema_version: 1, row_count: rows.length, missing_required: missing, duplicate_order_ids: duplicates, cancelled_orders: cancelled, mixed_date_formats: mixed, nonpositive_quantities: quantities, nonpositive_prices: prices, decision: missing || duplicates ? "BLOCK" : flags.length ? "REVIEW" : "READY", risk_flags: flags };
}

function download(name, value) { const url = URL.createObjectURL(new Blob([JSON.stringify(value, null, 2)], { type: "application/json" })); const link = Object.assign(document.createElement("a"), { href: url, download: name }); link.click(); URL.revokeObjectURL(url); }
function show(id) { document.getElementById(id).classList.remove("hidden"); }

document.getElementById("profile").addEventListener("click", async () => {
  try { const file = document.getElementById("csv-file").files[0]; if (!file) throw new Error("Choose a CSV file first."); diagnostic = profile(await file.text()); document.getElementById("decision").textContent = `Decision: ${diagnostic.decision}`; document.getElementById("decision").className = `decision-${diagnostic.decision.toLowerCase()}`; document.getElementById("diagnostic").textContent = JSON.stringify(diagnostic, null, 2); show("diagnostic-panel"); }
  catch (error) { window.alert(error.message); }
});
document.getElementById("questions").addEventListener("click", () => { policyQuestions = diagnostic.risk_flags.filter((flag) => questionsByFlag[flag]).map((flag) => ({ id: questionsByFlag[flag][0], prompt: questionsByFlag[flag][1], risk_flag: flag })); const form = document.getElementById("policy-form"); form.replaceChildren(); for (const question of policyQuestions) { const label = document.createElement("label"); label.htmlFor = question.id; label.textContent = question.prompt; const input = document.createElement("input"); input.id = question.id; input.value = "UNKNOWN"; form.append(label, input); } show("policy-panel"); });
document.getElementById("contract").addEventListener("click", () => { const answers = Object.fromEntries(policyQuestions.map((question) => [question.id, document.getElementById(question.id).value.trim() || "UNKNOWN"])); const unknown = policyQuestions.filter((question) => answers[question.id] === "UNKNOWN").map((question) => question.risk_flag); dataContract = { schema_version: 1, purpose: document.getElementById("purpose").value, decision: unknown.length ? "REVIEW" : diagnostic.decision, required_fields: required, policy_answers: answers, unknown_risk_flags: unknown, evidence: { diagnostic_decision: diagnostic.decision, raw_rows_transmitted: false } }; document.getElementById("contract-output").textContent = JSON.stringify(dataContract, null, 2); show("contract-panel"); });
document.getElementById("download-diagnostic").addEventListener("click", () => download("schemalens-diagnostic.json", diagnostic));
document.getElementById("download-contract").addEventListener("click", () => download("schemalens-order-import-contract.json", dataContract));
