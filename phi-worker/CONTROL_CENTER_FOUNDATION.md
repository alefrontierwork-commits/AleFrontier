# AleFrontier Control Center — Epic 1 Foundation

Implemented from the Control Center specification:

- `settings.json`, `customers.json`, `work_items.json`, `payments.json`
- Versioned collection schemas
- Customer, work-item, payment services
- Valid work-status transition rules
- Payment totals computed from received payment records
- Transaction journal plus atomic file replacement
- Metadata-only audit log
- Non-mutating legacy migration preview
- Local backup creation

The first GUI screen should consume this repository rather than directly edit
JSON files. PC queue v2, Control Center dashboard, Gmail setup, and migration
execution remain later tickets.
