# AI Automation Starter Pack — Troubleshooting

`workflow_checker.py` stops without writing a checklist whenever the input is
unsafe or incomplete. Each case below has a synthetic example in
`examples/failures/`; run it to see the exact message.

```bash
python workflow_checker.py examples/failures/01_missing_review_rules.json out.md
```

| Example | Message starts with | Cause | Fix |
|---|---|---|---|
| `01_missing_review_rules.json` | `Missing or invalid review_rules.` | A required field is absent | Add all five fields from `workflow_template.json` |
| `02_blank_source_fact.json` | `Missing or invalid source_facts.` | A list contains an empty or spaces-only item | Delete the empty item or write the fact |
| `03_api_key_in_fact.json` | `Unsafe content: looks like a API key.` | Text matches a known API-key prefix | Remove the key; keep secrets outside the workflow file |
| `04_email_in_output.json` | `Unsafe content: looks like a email address.` | An email address is present | Use a role placeholder such as `[owner]` |
| `05_broken_json.json` | `Input file is not valid JSON (line N, column M)` | Trailing comma or other JSON syntax error | Fix the syntax at the reported line; a JSON validator in your editor helps |

Other messages:

- `Input file not found:` — check the path and the current folder.
- `Input file is not UTF-8 text.` — re-save the file as UTF-8 (a UTF-8 BOM is accepted).
- `Usage:` — pass exactly two arguments: the workflow JSON and the checklist path to write.

The safety check is a guard rail for obvious patterns, not a guarantee. A file
that passes can still contain private data; review it before sharing.
