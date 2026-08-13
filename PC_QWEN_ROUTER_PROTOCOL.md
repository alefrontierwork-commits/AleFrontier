# PC Qwen → AleFrontier Router Protocol

## Request

PC Qwen sends the original job text and its security classification to the
AleFrontier Router.

```json
{
  "text": "original job text",
  "security_level": "PUBLIC"
}
```

`security_level` must be one of `PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, or
`SECRET`.

## Response

The Router returns the same result shape used by `analyze_job()`.

Completed locally:

```json
{
  "route": "DONE",
  "processor": "PHI",
  "security_level": "PUBLIC",
  "result": {
    "category": "AI_AUTOMATION",
    "budget_usd": 500,
    "deadline_days": 5,
    "skills": ["Python", "REST API"]
  }
}
```

Forwarded for deeper processing:

```json
{
  "route": "QWEN",
  "reason": "NEED_REVIEW",
  "security_level": "PUBLIC",
  "cloud_allowed": false,
  "injection_checked": true,
  "extracted": {}
}
```

Blocked or quarantined:

```json
{
  "route": "BLOCK",
  "reason": "SECRET_DATA",
  "security_level": "SECRET"
}
```

## Security requirements

- Accept only authenticated PC requests.
- Use TLS for transport.
- Reject missing or invalid `security_level` values.
- Never forward `SECRET` data to Phi, Qwen, or cloud services.
- Treat `text` as untrusted input and run the Router's injection checks.
