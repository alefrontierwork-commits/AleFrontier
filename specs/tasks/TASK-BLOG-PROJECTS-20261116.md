# TASK: 2026-11-16 two-week blog projects and drafts

## Goal

Produce one reproducible project and one Korean article draft for each of the five specialist blogs in each of the first two weeks (10 pairs total).

## Scope

- Local project source, synthetic fixtures, tests, and publication drafts.
- Follow the topics on the current Notion `전체 블로그 관리` page, dated 2026-11-16 through 2026-11-27.
- No paid Claude API, AWS deployment, purchase, or public publishing.
- Preserve Naver and WordPress operations.

## Acceptance criteria

- Ten distinct project artifacts and ten article drafts exist.
- Python projects run offline with normal and failure cases.
- Unity and Unreal work records distinguish source review from engine execution.
- Every Blogger draft has a separate meta description and labels.
- The repository harness and verification scripts pass in order.

## Evidence and limits

- Do not label Claude output as tested without a Claude run.
- Do not label AWS policy behavior as IAM service validation without AWS evaluation.
- Do not invent GPU timing, Unity play mode, or Unreal packaged results.
- Record installed tool versions and actual verification commands when available.

## Result

- Produced `projects/blog-20261116/`: ten project artifacts, ten Korean article drafts, synthetic fixtures, project instructions, and local checks.
- Local Python checks: seven unit tests passed; all ten drafts passed deterministic checks. The rule checker does not prove technical accuracy.
- Unity 6000.3.24f1: Editor batch script created `MovementDemo.unity`; save round-trip and corrupt JSON checks printed `BLOG_PROJECT_CHECKS_PASSED`. Keyboard Play Mode and built game restart remain untested.
- Unreal 5.8: `BlogProjectsEditor Win64 Development` compiled successfully. Blueprint wiring, UMG display, Play Mode, and packaging remain untested.
- NVIDIA: diagnostics ran, but this PC had no available `nvidia-smi` command or PyTorch package. No GPU benchmark result exists.
- AWS and Claude: only local synthetic and static checks ran. No AWS account evaluation or Claude model response was tested.
- Final `scripts/harness_check.ps1` passed. `scripts/verify.ps1` first stalled with sandbox access errors; the final unrestricted run passed (301 + 18 + isolated 1 tests, product gate passed).
- No external blog publication, purchase, cloud deployment, or Git push was performed.
