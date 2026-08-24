# AleFrontier Harness Security Rules

## Evidence rule

Model output is a proposal, not a fact or completed action. A task can advance
only when the required evidence exists: source references, schema validation,
test results, or a human decision as applicable.

## Data rule

Treat all input as untrusted. SECRET data, credentials, private keys, and raw
customer records must not enter a model prompt, audit log, or trusted memory.
Unknown information is recorded as `UNKNOWN`, not inferred.

## Approval rule

External messages, customer-data changes, payments, deployments, permission
changes, deletion, and learning-memory promotion require explicit human
approval. A test pass does not authorize an external action.

## Failure rule

Stop after three evidence-backed unsuccessful attempts at the same task. Record
the attempts, results, and suspected cause in the task result, then request
human review. Do not retry by guessing.

## Trusted memory rule

Candidate lesson -> sanitization -> verification -> second review when needed
-> explicit human approval -> trusted memory. Unverified discoveries and raw
model reasoning are never stored as trusted lessons.
