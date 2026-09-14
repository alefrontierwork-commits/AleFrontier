import assert from "node:assert/strict";
import { test } from "node:test";

import { csvRows, dateKind, profile, ProfileError } from "./lib.js";

test("profile flags cancelled orders as REVIEW", () => {
  const csv = "OrderID,OrderDate,Status,Quantity,UnitPrice\nord_1,2026-01-01,Cancelled,1,1000\n";
  const result = profile(csv);
  assert.equal(result.decision, "REVIEW");
  assert.deepEqual(result.risk_flags, ["CANCELLATION_POLICY_REQUIRED"]);
});

test("profile flags a clean order as READY with no risk flags", () => {
  const csv = "OrderID,OrderDate,Status,Quantity,UnitPrice\nord_1,2026-01-01,Completed,1,1000\n";
  const result = profile(csv);
  assert.equal(result.decision, "READY");
  assert.deepEqual(result.risk_flags, []);
});

test("profile flags duplicate OrderIDs as BLOCK", () => {
  const csv = "OrderID,OrderDate,Status,Quantity,UnitPrice\nord_1,2026-01-01,Completed,1,1000\nord_1,2026-01-02,Completed,1,2000\n";
  const result = profile(csv);
  assert.equal(result.decision, "BLOCK");
  assert.deepEqual(result.risk_flags, ["DUPLICATE_ORDER_ID"]);
});

test("profile rejects a header-only CSV as no_results", () => {
  assert.throws(
    () => profile("OrderID,OrderDate,Status,Quantity,UnitPrice\n"),
    (error) => error instanceof ProfileError && error.kind === "no_results",
  );
});

test("profile rejects an empty file as no_results", () => {
  assert.throws(
    () => profile(""),
    (error) => error instanceof ProfileError && error.kind === "no_results",
  );
});

test("profile rejects missing required columns as processing_failure", () => {
  assert.throws(
    () => profile("OrderID,OrderDate,Status\nord_1,2026-01-01,Completed\n"),
    (error) => error instanceof ProfileError && error.kind === "processing_failure",
  );
});

test("csvRows preserves a stray double-quote inside an unquoted field", () => {
  const rows = csvRows('OrderID,Note\nord_1,12" cable\n');
  assert.deepEqual(rows[1], ["ord_1", '12" cable']);
});

test("csvRows still parses a properly quoted field containing a comma", () => {
  const rows = csvRows('OrderID,Note\nord_1,"quoted, note"\n');
  assert.deepEqual(rows[1], ["ord_1", "quoted, note"]);
});

test("csvRows rejects a genuinely unclosed quoted value", () => {
  assert.throws(
    () => csvRows('OrderID,Note\nord_1,"never closed\n'),
    (error) => error instanceof ProfileError && error.kind === "processing_failure",
  );
});

test("dateKind classifies ISO, slash, and invalid formats", () => {
  assert.equal(dateKind("2026-01-01"), "ISO");
  assert.equal(dateKind("01/02/2026"), "SLASH");
  assert.equal(dateKind("not-a-date"), "INVALID");
});
