# TASK: Robotics-first two-week specialist blog series

## Goal

Replace the initial general-topic two-week drafts with a coherent robotics entry series for the five specialist blogs, using only the user's two laptops and one desktop.

## Scope and authority

- Reference robot: simulated differential-drive mobile robot; no physical hardware claim.
- Weeks: 2026-11-16 to 2026-11-29, one project and one draft per specialist blog per week.
- Preserve the former `projects/blog-20261116/` package as an archived planning/draft record.
- No paid API calls, AWS resource creation, purchases, public publication, or Git push.
- Update the Notion `전체 블로그 관리` two-week topic table after local artifacts are reviewable.

## Acceptance criteria

- Ten robotics-focused, platform-appropriate project artifacts and ten Korean article drafts.
- Shared robot scenario and explicit cross-blog dependencies, with tests on synthetic data.
- Unity and Unreal source compiles in installed editors; actual Play Mode is separately labeled.
- NVIDIA Isaac Sim suitability is based on official hardware criteria, with observed and unknown fields separated.
- Claude, AWS, ROS 2, Isaac Sim and physical-robot results are never inferred from local mock tests.
- `scripts/harness_check.ps1` then `scripts/verify.ps1` pass.

## Result

Ten robotics project artifacts and ten Korean drafts are in `projects/robotics-blog-20261116/`. Local Python, Unity Editor batch, and Unreal Editor C++ checks passed; Play Mode and external integrations remain unverified. Repository verification and Notion schedule update are tracked separately.
