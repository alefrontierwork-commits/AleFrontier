# AI Automation Starter Pack — Quick Start

1. Copy `workflow_template.json` and replace only its local workflow details.
2. Run `python workflow_checker.py workflow.json review_checklist.md`.
3. Use the workflow brief prompt with approved facts only.
4. Review the output against the generated checklist before any external action.

This package does not call an AI service, store API keys, connect to a browser,
or run unattended workflows.

The output path must not already exist; choose a new filename for each review.
Input and output cannot be the same path. `source_facts` and `review_rules` must
be nonempty lists of nonblank text; the other required fields must be nonblank
text. Invalid inputs stop before creating output. This is schema validation,
not a detector for secrets or proof that a claim is true. Inspect inputs before
using any prompt with an external AI service. A generated checklist is still
unchecked and does not grant approval.

Verify locally: `python -m unittest -v test_workflow_checker` from this folder.
