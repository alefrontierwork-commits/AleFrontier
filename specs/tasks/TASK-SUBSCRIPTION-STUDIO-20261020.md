# Subscription studio automation

User requested subscription-based Codex production and Claude final review.
Scope: explicit opt-in local CLI orchestration, existing STEP4 and candidate gate.
Never extract OAuth tokens or call provider APIs with them. Remove API overrides
from child environments, verify native login type, fail closed on errors.
Use bounded single-file Python projects for the first implementation. Codex
creates source/manual/tests in a dedicated job folder with workspace sandbox.
Claude reviews and reruns the fixed unittest command with restricted tools.
The UI must disclose cloud transmission and generated-code execution.
No automatic candidate save, package installation, deployment or training.
Verification: focused tests, synthetic native CLI run, browser check, then
scripts/harness_check.ps1 followed by scripts/verify.ps1.
Status: complete for the stated single-file Python scope.

## Verification and delivery
- Browser one-click production run completed Codex generation/tests, Claude rerun/review and actual local Qwen review in 293.8 seconds. Job: tools/local-step4/data/jobs/dcd0dbc4-546c-4dc4-900a-7dd9769cd824. Claude tool output records 8 tests, OK. Four output fields were nonempty; candidate count stayed 0 with candidate approval unchecked.
- Screenshot: tools/local-step4/verification/subscription-complete.png. Model opinions are not execution or security certification evidence; command results are separately stored in codex-verification.json and verification.json.
- `node --test tools/local-step4/test.cjs tools/local-step4/integration.test.cjs tools/local-step4/subscription.test.cjs`: 15/15 passed on final build.
- `scripts/harness_check.ps1` followed by `scripts/verify.ps1`: exit 0. Product gate passed (32 tests, 132 formula parity cases). Python phases: 293 + 18 + 1 passed; the separately executed GUI test was not skipped. One audioop deprecation warning.
- Downloads HTML updated with SHA256 equality to generated standalone build. Previous version backup: C:/Users/ahnse/Downloads/tri_ai_pipeline_studio_gemini_codex_claude.html.backup-subscription-20261020-004826.
- Studio server restarted with subscription routes, PID 4976. No system startup registration.

## Diagnosis record
- First two synthetic runs stopped with no Codex execution evidence. A direct sandbox write probe passed; explicitly preserving the installed elevated Windows sandbox while ignoring unrelated user configuration enabled production/tests.
- Third integrated attempt stopped at Claude authentication. Human explicitly approved continued diagnosis after the three-attempt rule. Native stream reported expired OAuth, not a code-generation error. User reauthenticated; official CLI reported Login successful. Separate Claude verification then reran 7 tests successfully, followed by the browser integrated 8-test run above.
- API credential and endpoint variables are removed only from subprocess environments. Original PC settings are unchanged. Native auth status is checked and API fallback is prohibited.
- UI delivery wording was corrected after a model misread the orchestration label as a requirement to implement a CLI. Preset buttons lock during execution and input snapshot checks reject stale outputs.

## Limits
- Local Windows CLI mode, small standard-library Python modules only. No package install, GUI packaging, deployment, automated training or trusted-memory promotion.
- Subscription quotas apply; stages 1–3 send authorized sanitized project content to OpenAI/Anthropic. Only STEP4 inference is local. New mode runs in the studio; existing Python/n8n exports retain their separate API/local paths.
- Tests can miss defects and LLM reviews can be wrong. A successful tool invocation is not a claim of complete product quality. Candidate JSONL remains explicitly approved and unverified.
