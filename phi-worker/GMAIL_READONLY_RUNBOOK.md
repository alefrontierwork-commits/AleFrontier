# Gmail read-only runbook

The local agent accepts Gmail connector search output as JSON through `gmail_sync.import_gmail_results`.

1. Search Gmail with `in:inbox -in:spam -in:trash newer_than:30d`.
2. Read shortlisted messages with the Gmail connector.
3. Export only message id, sender, subject, body/snippet, received time, and attachment metadata.
4. Import the JSON in the integrated agent using **Gmail 결과 가져오기**.
5. Run Phi analysis and review the recommended stage/action.

The local agent never sends, deletes, downloads, opens, or analyzes attachments. Gmail connector writes must remain unused.
