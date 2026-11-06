# Studio repair and export integration — 2026-10-19

## Original findings and fixes

| Original issue | Resolution |
|---|---|
| Fixed PASS and invented percentages on offline Ollama | Removed all simulation fallback paths. Non-2xx, missing content and truncated responses fail visibly. Status is MODEL_REVIEW_ONLY, not PASS. |
| STEP 4 received character counts | Browser, Python and n8n submit the same requirements/design/code/manual packet to /api/audit. |
| External CDN and persistent browser keys | Offline compiled CSS, no external fonts/scripts. Keys remain in tab memory, Python environment or explicitly configured n8n credentials. Legacy browser key entries are removed without reading. |
| Arbitrary local LLM URL | Fixed loopback bridge and fixed installed local model; remote-model metadata rejected. |
| Python missing Ollama and invalid f-string | Real standard-library Python client calls local service; raw source template replaces nested string generator. |
| Unverified automatic training | Candidate save requires explicit confirmation/CLI flag; UNVERIFIED_CANDIDATE and training_approved=false. No training process or trusted-memory update. |
| Array overwrite and refresh loss | Shared append-only disk candidates with content hash dedup; previous records preserved. |
| Modelfile incorrectly called training and injected raw text | Fixed prompt-only configuration; no user artifacts in SYSTEM or executable directives. |
| n8n lacked gates and relied on Docker host binding | Native loopback n8n, local session authorization, shared policy, explicit optional candidate branch, no execution-data persistence. |
| Webhook URL innerHTML injection | Canonical loopback URL validator and textContent. Tracker names are escaped too. |
| Design truncation and manual lacking code | Complete source passed through shared prompts; oversize requests fail instead of truncating. |

Also removed automatic model execution on page load, cloud simulation fallbacks, fake initial revenue projects and unconditional completion. Full bundle includes STEP 4. Source changes invalidate old review/candidate approval. Controls lock during execution. Pass-to-next only updates prompts; it never triggers an unapproved cloud call.

## Verification boundaries

Native n8n validates credential references even in branches that are not executed. The final export omits empty cloud credential references; users configure Generic Credential Type > Header Auth only for optional cloud generation. The deployed local-only workflow passed Ping without cloud credentials. Cloud calls without keys fail at the bridge.

- Unit/integration regressions cover cloud approval gates, full prompt forwarding, response completion, secret-pattern detection, URL/Origin/Host/token boundaries, JSONL persistence/dedup and Python exit codes.
- After explicit human review, actual n8n 2.43.8 runtime verification passed with synthetic credential bindings in an isolated database and one real local Qwen call. Studio proxy, four outputs, candidate append/dedup, cloud fixture branches, missing authorization, offline/truncated errors, and unmodified exported Python success/failure paths passed. Evidence: verification/runtime-1792420737299/evidence.json. Live cloud providers were not called.
- Browser verification checks served studio UI, complete input packet and local result rendering. It does not constitute exhaustive visual or accessibility testing.
- Live Gemini/OpenAI/Anthropic credentials and account-specific model availability are not tested. No customer data is used.
- Secret scanning is heuristic; JSONL is local plaintext. Oversize project review is rejected, not silently shortened. LLM opinions still need execution evidence and human review.

Final command results and evidence locations are recorded in specs/tasks/TASK-STUDIO-INTEGRATION-20261019.md.
