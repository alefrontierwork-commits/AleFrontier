# TASK-2026-LOCAL-ASSISTANT-INSTALL: AleFrontier local assistant

## Goal

Install an Ollama model for general AleFrontier drafting, analysis, and planning,
with Korean instructions and a reproducible local smoke check.

## Scope

- In scope: Gemma4 12B, a separate `alefrontier-local` model, usage documentation.
- Out of scope: production router migration, automatic external actions, fine-tuning.

## Inputs and evidence

- User explicitly requested local AI installation using Ollama.
- Existing Ollama 0.32.7; approximately 32 GB RAM; Intel Arc B390.
- Official model: https://ollama.com/library/qwen3.5:9b
- User subsequently requested one additional model recommendation, then asked to
  proceed after Gemma4 12B was recommended. The active installation target is
  https://ollama.com/library/gemma4:12b; Qwen is not downloaded by this step.
- First `ollama pull qwen3.5:9b` failed with Windows socket access denied.
- Two enabled outbound rules named `AleFrontier - Block Ollama Internet`
  explicitly block ollama.exe. The registry responds to a separate HTTPS probe.

## Acceptance criteria

- [x] Base and custom model appear in the local Ollama model list.
- [x] Synthetic Korean task and structured extraction smoke checks pass.
- [x] Existing outbound blocking rules are enabled after installation.
- [x] `scripts/harness_check.ps1` passes.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: MEDIUM for a temporary firewall change; LOW for local model setup.
- User authorized installing a local model. The elevated installation approval
  explicitly covered temporarily disabling the two rules and restoring them.
  The installer was launched with Windows elevation and download began.
- Download contains public model artifacts. Prompts use synthetic data only.
- This standalone assistant does not alter the production PC-only routing policy.

## Forbidden

- Do not access customer records or credentials.
- Do not weaken firewall rules permanently or alter unrelated rules.
- Do not give the model file, shell, network, or publication tools.
- Do not claim broad business accuracy based on smoke checks.

## Completion record

- Status: complete. `gemma4:12b` and the AleFrontier-configured
  `alefrontier-local` are installed locally.
- Files changed: this task; `phi-worker/local-assistant/Modelfile`, `README.md`,
  `smoke_check.py`, `finish_install.py`; `scripts/download_local_assistant_model.ps1`; event log.
- Verification: `scripts/harness_check.ps1` exit 0, 10 required artifacts checked.
- `scripts/verify.ps1` exit 0: 179 passed, 1 skipped in 43.73s. The skipped case
  is the opt-in live PC Qwen worker check (`ALEFRONTIER_RUN_PC_QWEN_SMOKE=1`).
  Full live verification remains outstanding; model installation is not complete.
- Download evidence: `download-result.json` records `download_ok: true` and
  `firewall_restored: true` at 2026-09-16 16:22:58 KST.
- Offline smoke: all three synthetic checks passed. The first response, including
  model load, took 39.16 seconds; warmed responses were 4.27 seconds and 6.62
  seconds, at 11.33-13.31 generated tokens/second.
- `ollama ps`: `alefrontier-local` loaded fully on the Intel Arc B390 GPU with
  8,192-token context.
- Final verification: `scripts/harness_check.ps1` exit 0; `scripts/verify.ps1`
  exit 0. The verification result was recorded in the Obsidian event log.
- Remaining risks: task-specific output quality still requires a real input set
  and human review. Numeric calculations, code, and external actions require
  independent verification and approval.
- Confidence: HIGH for local installation and the listed synthetic checks;
  MEDIUM for broad business work until task-specific evaluation is run.
- Confidence: preparation checked; runtime checks pending installation.
