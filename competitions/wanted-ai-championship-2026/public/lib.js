// Pure, dependency-free profiling logic shared by the browser UI (app.js)
// and the Node test suite (lib.test.mjs). No DOM access here.

export const required = ["OrderID", "OrderDate", "Status", "Quantity", "UnitPrice"];

export const questionsByFlag = {
  CANCELLATION_POLICY_REQUIRED: ["cancelled_status", "How should cancelled orders affect KPIs?"],
  DATE_POLICY_REQUIRED: ["date_format", "Which date format should this import require?"],
  QUANTITY_POLICY_REQUIRED: ["nonpositive_quantity", "How should non-positive quantities be treated?"],
  PRICE_POLICY_REQUIRED: ["nonpositive_price", "How should non-positive prices be treated?"],
  DUPLICATE_ORDER_ID: ["duplicate_order_id", "What is the authoritative rule for duplicate OrderIDs?"],
  MISSING_REQUIRED_FIELD: ["missing_required_field", "Should records missing required fields be rejected?"],
};

export class ProfileError extends Error {
  constructor(kind, message) { super(message); this.kind = kind; }
}

export function csvRows(text) {
  // A `"` only opens a quoted field when it is the first character of that
  // field; a `"` appearing after other characters is a literal (e.g. 12" cable).
  const rows = []; let row = []; let cell = ""; let quoted = false;
  for (let index = 0; index < text.length; index += 1) {
    const char = text[index];
    if (quoted) {
      if (char === '"' && text[index + 1] === '"') { cell += char; index += 1; }
      else if (char === '"') quoted = false;
      else cell += char;
    }
    else if (char === '"' && cell === "") quoted = true;
    else if (char === ",") { row.push(cell.trim()); cell = ""; }
    else if (char === "\n" || char === "\r") { if (char === "\r" && text[index + 1] === "\n") index += 1; row.push(cell.trim()); if (row.some(Boolean)) rows.push(row); row = []; cell = ""; }
    else cell += char;
  }
  if (quoted) throw new ProfileError("processing_failure", "CSV has an unclosed quoted value.");
  row.push(cell.trim()); if (row.some(Boolean)) rows.push(row);
  return rows;
}

export function dateKind(value) { return /^\d{4}-\d{2}-\d{2}$/.test(value) ? "ISO" : /^\d{2}\/\d{2}\/\d{4}$/.test(value) ? "SLASH" : "INVALID"; }

export function profile(text) {
  const rows = csvRows(text);
  if (rows.length === 0) throw new ProfileError("no_results", "The CSV has no header row and no order rows.");
  if (rows.length < 2) throw new ProfileError("no_results", "The CSV has a header row but no order rows to profile.");
  const headers = rows.shift(); const indexes = Object.fromEntries(required.map((name) => [name, headers.indexOf(name)]));
  if (Object.values(indexes).some((index) => index < 0)) throw new ProfileError("processing_failure", `Missing required columns: ${required.filter((name) => indexes[name] < 0).join(", ")}`);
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
