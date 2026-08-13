# Subscription review workflow

This workflow uses Codex and Claude subscriptions manually; it does not use paid APIs.

1. Create a case from an approved local task:

```powershell
python manual_review.py start review-work-00001 --record work-00001
```

2. Export a sanitized Codex packet, paste it into Codex, and save Codex's JSON-only result as `codex-result.json`.

```powershell
python manual_review.py export review-work-00001 --reviewer codex
python manual_review.py apply review-work-00001 --reviewer codex --file codex-result.json
```

3. Export the integrated Claude packet, review it in Claude, then save its JSON-only result as `claude-result.json`.

```powershell
python manual_review.py export review-work-00001 --reviewer claude
python manual_review.py apply review-work-00001 --reviewer claude --file claude-result.json
```

4. Approve, export a final Claude integrity packet, then save the sanitized result for Phi.

```powershell
python manual_review.py approve review-work-00001
python manual_review.py export review-work-00001 --reviewer claude_final
python manual_review.py apply review-work-00001 --reviewer claude_final --file claude-final.json
python manual_review.py learn review-work-00001
```

Packets omit sender, email body, attachments, and sensitive values.
