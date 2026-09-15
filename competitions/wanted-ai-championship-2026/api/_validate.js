// Mirrors contracts.py's aggregate-only boundary in JS for the serverless adapter.
// No order rows, customer identifiers, or free-text beyond these fields are valid.

const PURPOSES = new Set(["sales_dashboard", "inventory", "settlement_review"]);
const DECISIONS = new Set(["READY", "REVIEW", "BLOCK"]);
const RISK_FLAGS = new Set([
  "MISSING_REQUIRED_FIELD",
  "DUPLICATE_ORDER_ID",
  "CANCELLATION_POLICY_REQUIRED",
  "DATE_POLICY_REQUIRED",
  "QUANTITY_POLICY_REQUIRED",
  "PRICE_POLICY_REQUIRED",
]);
const DIAGNOSTIC_KEYS = new Set([
  "schema_version", "row_count", "missing_required", "duplicate_order_ids",
  "cancelled_orders", "mixed_date_formats", "nonpositive_quantities",
  "nonpositive_prices", "decision", "risk_flags",
]);
const AGENT_INPUT_KEYS = new Set(["schema_version", "purpose", "columns", "diagnostic", "instruction"]);

function sameKeys(object, keys) {
  const objectKeys = Object.keys(object);
  return objectKeys.length === keys.size && objectKeys.every((key) => keys.has(key));
}

function validateDiagnostic(value) {
  if (typeof value !== "object" || value === null || Array.isArray(value)) throw new Error("diagnostic must be an object");
  if (!sameKeys(value, DIAGNOSTIC_KEYS)) throw new Error("diagnostic fields are invalid");
  if (value.schema_version !== 1) throw new Error("unsupported diagnostic schema_version");
  for (const key of DIAGNOSTIC_KEYS) {
    if (key === "schema_version" || key === "decision" || key === "risk_flags") continue;
    if (!Number.isInteger(value[key]) || value[key] < 0) throw new Error(`diagnostic.${key} must be a non-negative integer`);
  }
  if (value.row_count < 1) throw new Error("diagnostic.row_count must be at least 1");
  if (!DECISIONS.has(value.decision)) throw new Error("diagnostic.decision is invalid");
  if (!Array.isArray(value.risk_flags) || new Set(value.risk_flags).size !== value.risk_flags.length || !value.risk_flags.every((flag) => RISK_FLAGS.has(flag))) {
    throw new Error("diagnostic.risk_flags is invalid");
  }
  return value;
}

// The only payload this endpoint accepts: aggregate diagnostic + schema/purpose metadata.
// Raw CSV rows are never a valid field here, by construction.
function validateAgentInput(value) {
  if (typeof value !== "object" || value === null || Array.isArray(value)) throw new Error("agent input must be an object");
  if (!sameKeys(value, AGENT_INPUT_KEYS)) throw new Error("agent input fields are invalid");
  if (value.schema_version !== 1 || !PURPOSES.has(value.purpose)) throw new Error("agent input version or purpose is invalid");
  if (!Array.isArray(value.columns) || value.columns.length === 0 || !value.columns.every((column) => typeof column === "string" && column.trim())) {
    throw new Error("agent input columns must be non-empty strings");
  }
  if (typeof value.instruction !== "string" || !value.instruction.trim()) throw new Error("agent input instruction is required");
  validateDiagnostic(value.diagnostic);
  return value;
}

const MAX_EXPLANATION_LENGTH = 2000;

function validateExplanationText(text) {
  if (typeof text !== "string") throw new Error("model returned a non-text explanation");
  const trimmed = text.trim();
  if (!trimmed) throw new Error("model returned an empty explanation");
  if (trimmed.length > MAX_EXPLANATION_LENGTH) throw new Error("model explanation exceeds the length cap");
  return trimmed;
}

module.exports = { validateAgentInput, validateDiagnostic, validateExplanationText, MAX_EXPLANATION_LENGTH };
