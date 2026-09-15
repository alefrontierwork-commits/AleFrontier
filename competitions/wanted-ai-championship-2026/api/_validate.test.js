// Runnable self-check: `node api/_validate.test.js`
const assert = require("node:assert/strict");
const { validateAgentInput, validateExplanationText } = require("./_validate");

const validDiagnostic = {
  schema_version: 1, row_count: 10, missing_required: 0, duplicate_order_ids: 0,
  cancelled_orders: 1, mixed_date_formats: 0, nonpositive_quantities: 0,
  nonpositive_prices: 0, decision: "REVIEW", risk_flags: ["CANCELLATION_POLICY_REQUIRED"],
};
const validAgentInput = {
  schema_version: 1, purpose: "sales_dashboard",
  columns: ["OrderID", "OrderDate", "Status", "Quantity", "UnitPrice"],
  diagnostic: validDiagnostic,
  instruction: "Ask only policy questions required by risk_flags; do not invent corrections.",
};

assert.deepEqual(validateAgentInput(validAgentInput), validAgentInput);

assert.throws(() => validateAgentInput({ ...validAgentInput, purpose: "not_a_purpose" }));
assert.throws(() => validateAgentInput({ ...validAgentInput, extra_field: "orders.csv" }));
assert.throws(() => validateAgentInput({
  ...validAgentInput,
  diagnostic: { ...validDiagnostic, risk_flags: ["NOT_A_FLAG"] },
}));

assert.equal(validateExplanationText("  Duplicate OrderIDs risk double-counting revenue.  "), "Duplicate OrderIDs risk double-counting revenue.");
assert.throws(() => validateExplanationText(""));
assert.throws(() => validateExplanationText("x".repeat(2001)));
assert.throws(() => validateExplanationText(null));

console.log("_validate.test.js: all assertions passed");
