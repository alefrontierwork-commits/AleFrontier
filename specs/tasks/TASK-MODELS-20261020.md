# TASK-MODELS-20261020: Studio model selection

## Goal
Pin user-selected Gemini 3.8 Flash, Codex GPT-5.6 Terra and Claude Sonnet 5.5, and verify subscription access.

## Scope
CLI invocation, studio defaults, Python export, n8n model forwarding, standalone HTML and live studio restart. No credential or global CLI setting changes.

## Evidence
User confirmed Terra after GPT-6 Luna subscription rejection. Official model IDs verified in vendor documentation. Terra and Sonnet tool-free subscription probes exited 0 on 2026-10-20.

## Acceptance criteria
- [x] Explicit CLI model flags and matching API defaults.
- [x] Actual Terra and Sonnet calls succeed.
- [x] Targeted tests and harness_check.ps1 then verify.ps1 pass.
- [x] Generated HTML copied and local server refreshed.

## Risk and authority
User authorized subscription calls and model configuration. No customer inputs; synthetic probe only. Gemini API not live tested; subscription workflow does not use Gemini.

## Completion record
Completed. Probe evidence: tools/local-step4/verification/model-selection/codex.json and claude.json.

Validation: node targeted tests 15/15; harness_check.ps1 exit 0; verify.ps1 exit 0 (293 + 18 + 1 Python tests, 32 product tests, 132 formula parity cases). Original Downloads HTML backed up and SHA256 matched; studio restarted as PID 21276; HTTP /studio 200 contains all selected defaults.

Authentication: Codex ChatGPT login; Claude child environment (API variables removed) reports claude.ai Pro without apiKeySource. Both requested model probes exit 0. No full project generation rerun with these models; Gemini API not live called.
