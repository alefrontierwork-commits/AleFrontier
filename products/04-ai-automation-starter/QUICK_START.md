# AI Automation Starter Pack — Quick Start

1. Copy `workflow_template.json` and replace only its local workflow details.
2. Run `python workflow_checker.py workflow.json review_checklist.md`.
   The checker stops without writing a checklist if a field is missing or the
   file looks like it contains an API key, password, email address, or card
   number. Replace those with synthetic placeholders and run it again.
   Every stop message is explained in `TROUBLESHOOTING.md`, with a runnable
   example in `examples/failures/`.
3. Use the workflow brief prompt with approved facts only.
4. Review the output against the generated checklist before any external action.

This package does not call an AI service, store API keys, connect to a browser,
or run unattended workflows.
