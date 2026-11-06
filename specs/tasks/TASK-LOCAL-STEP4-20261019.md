# TASK-LOCAL-STEP4: Studio audit and local connection

## Goal
Review the supplied Downloads HTML and connect an isolated local STEP 4 workbench to installed Ollama.

## Scope
- Review original browser, Python export and n8n paths without changing the Downloads source.
- Add an offline companion for sanitized complete artifacts, honest audit errors and persistent candidate JSONL.
- Exclude cloud API execution, automatic training and trusted-memory promotion.

## Inputs and evidence
- C:/Users/ahnse/Downloads/tri_ai_pipeline_studio_gemini_codex_claude.html
- Ollama API/modelfile/FAQ official documentation; local API smoke test and regression tests.

## Acceptance criteria
- [x] Findings reference original source lines.
- [x] Loopback-only workbench reaches installed local model with synthetic data.
- [x] Errors never become PASS; candidates require explicit sanitized-data confirmation.
- [x] Local regression tests and scripts/harness_check.ps1 then scripts/verify.ps1 pass.

## Risk and authority
- MEDIUM: local model and persistent candidate data.
- User authorized local connection; no external model call or trusted learning promotion.
- No credentials or customer data in tests, logs or prompts.

## Completion record
- Files changed: this task contract; tools/local-step4/{server.cjs,index.html,app.js,style.css,test.cjs,.gitignore,README.md,REVIEW.md}; observable event log.
- `node --test tools/local-step4/test.cjs`: final 7 passed, 0 failed. First sandbox attempt could not connect to loopback; test HTTP transport was then corrected to preserve explicit Host headers. Final test includes raw assignment-secret detection.
- `node --check tools/local-step4/app.js`: exit 0.
- `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1`: exit 0, 10 required artifacts.
- `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1`: final exit 0 outside sandbox; 32 product JS tests, product gate, 132 formula cases; Python phases 293 + 18 + 1 passed. The one deselected GUI test ran separately and passed. One third-party audioop deprecation warning.
- Initial sandbox repository verification emitted five errors and stalled; only its identified pytest process was stopped, recorded as failed, then the entire required sequence was rerun successfully outside the sandbox.
- Real smoke: synthetic addition specification with subtraction implementation returned MODEL_REVIEW_ONLY from installed qwen3.5:9b and identified the mismatch. No operational candidate data file was created. Browser displayed local model connected after final server restart.
- Original exported Python failed UTF-8 ast.parse at generated line 93 (unterminated f-string), documented as review evidence, not fixed in the source.
- User-facing server: http://127.0.0.1:8766 ; current process started for this task PID 38080 (do not reuse PID without validating process identity).
- Remaining risks: original studio exports remain defective; no n8n execution or SFT; model review can overstate risks; heuristic secret checks are incomplete; max 12KB input; local candidates are plaintext and not trusted memory. Offline workflow does not control unrelated OS software or sync clients.
- Obsidian repo events retained; sandboxed vault writes warned, elevated verification events mirrored successfully.
- Confidence: HIGH for tested local transport/validation/persistence behavior; no claim of exhaustive QA or security certification.
