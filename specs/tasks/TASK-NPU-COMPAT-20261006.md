# NPU compatibility check — 2026-10-06

## Goal
Verify this laptop's Windows, OpenVINO device detection, and actual Qwen/Phi text generation on Intel NPU.

## Scope
- Read system versions; install an isolated test environment and public model data.
- Run sequential short inference with explicit NPU selection; no CPU/GPU fallback.
- No production worker integration, driver update, or customer data.

## Evidence and acceptance
- [x] CPU: Intel Core Ultra X7 358H; Windows 11 Home build 26200; NPU driver 32.0.100.4724 (CIM query).
- [x] OpenVINO 2026.4.1 detects CPU, GPU, NPU.
- [x] NPU numerical smoke: ReLU([-1,2,-3,4]) == [0,2,0,4]; execution device NPU.
- [x] Qwen3-8B-int4-cw-ov short text generation on NPU.
- [x] Phi-3.5-mini-instruct-int4-gq-ov short text generation on NPU.
- [x] scripts/harness_check.ps1 then scripts/verify.ps1 pass.

## Risk and authority
Low risk local inference. User requested execution verification. Download/install sandbox approvals requested through tools. Only synthetic prompts; no credentials or customer data. Test environment and model data are in ignored .test-tmp.

## Completion record
Completed short-inference compatibility verification. Initial Python 3.12 base and phi-worker environment lacked OpenVINO. Installed a separate environment at `.test-tmp/npu-compat-env`: Python 3.12.10, OpenVINO 2026.4.1, OpenVINO GenAI 2026.4.1.0. Windows driver was not changed.

Both successful probes explicitly constructed `LLMPipeline(model_path, "NPU", MAX_PROMPT_LEN=512, MIN_RESPONSE_LEN=128)`, with deterministic generation capped at 48 new tokens. No AUTO/HETERO device was requested. Tokenization and host orchestration may still use CPU; this is not a claim that every operation executes on NPU.

| Model | Load/compile seconds | Capital question seconds | Arithmetic seconds | Observed output |
| --- | ---: | ---: | ---: | --- |
| OpenVINO/Phi-3.5-mini-instruct-int4-gq-ov | 59.399 | 1.172 | 0.790 | The capital of France is Paris.; 4 |
| OpenVINO/Qwen3-8B-int4-cw-ov | 54.585 | 1.539 | 0.812 | The capital of France is Paris.; 4 (empty think tags present) |

Qwen prompts included `/no_think`. Times are single-run wall-clock observations, not throughput benchmarks. Phi also generated the correct answers on an earlier run (40.146 seconds load, 0.839/0.448 seconds generation), but result-file saving was denied by the sandbox; the rerun above exited 0 and saved JSON successfully.

### Commands and evidence

- `Get-CimInstance Win32_Processor`, `Win32_OperatingSystem`, and `Win32_PnPSignedDriver`: hardware/OS/driver above. Sandbox denied CIM; approved read-only rerun succeeded.
- `.test-tmp/npu-compat-env/Scripts/python.exe -c ...`: `ov.Core().available_devices` returned CPU/GPU/NPU; full NPU name Intel AI Boost; NPU driver property 1004724. Explicit NPU ReLU numerical assertion passed, execution device NPU.
- `.test-tmp/npu-compat-env/Scripts/python.exe -u tmp/npu_compat_smoke.py .test-tmp/npu-models/Phi-3.5-mini-instruct-int4-gq-ov tmp/npu-phi-result.json`: exit 0, two nonempty correct outputs.
- `.test-tmp/npu-compat-env/Scripts/python.exe -u tmp/npu_compat_smoke.py .test-tmp/npu-models/Qwen3-8B-int4-cw-ov tmp/npu-qwen-result.json`: exit 0, two nonempty correct outputs.
- `powershell -ExecutionPolicy Bypass -File scripts/harness_check.ps1`: exit 0, 10 required artifacts/policy links verified.
- `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1`: final approved run exit 0; 32 JS tests, product artifact checks, 132 formula parity cases, 293 + 18 + 1 Python tests passed. One GUI test deselected in the middle phase was executed in the final isolated phase. One existing audioop deprecation warning. Initial sandbox run failed to create a temporary directory; approved rerun passed.

### Earlier unsuitable model probe

`llmware/qwen2.5-1.5b-instruct-ov` was stopped during initial compilation after more than 6 minutes, without observing text generation. Its IR metadata records INT4_ASYM, ratio 0.8, unlike Intel's current symmetric ratio-1.0 NPU guidance. This does not establish that Qwen2.5 is universally unsupported or that quantization was the proven cause of the delay. The successful replacement uses INT4_SYM, ratio 1.0, group size -1. The initial download remains in the isolated test folder.

### Artifacts and limits

- Scope/results: this file; probe script: `tmp/npu_compat_smoke.py`; raw successful results: `tmp/npu-phi-result.json`, `tmp/npu-qwen-result.json`.
- Environment and approximately 7.9 GB of downloaded model data remain in ignored `.test-tmp`; they are not wired into the production worker.
- Events recorded through `scripts/log_obsidian_event.ps1`; some sandbox vault mirrors warned, while repo events were retained and approved command events mirrored successfully.
- Verified scope: these exact models, installed runtime/driver, sequential short English inference. Long contexts, Korean workload quality, concurrent serving, power efficiency and long-duration stability remain untested.
- Confidence: HIGH for observed short-inference compatibility; no universal compatibility guarantee.
