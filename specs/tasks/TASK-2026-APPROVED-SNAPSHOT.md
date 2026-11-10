# Approved-file scheduled snapshot

## Goal

Replace the PC1 three-hour whole-repository snapshot with an exact-file approval gate while preserving current staging, files, and autostash.

## Acceptance criteria

- Keep the existing scheduled task identity and three-hour cadence; do not create a duplicate.
- Use an approval manifest outside Git and OneDrive with repository, base commit, tracked relative path, byte count, and SHA-256 for each reviewed UTF-8 file.
- Stop on existing staging, unmerged files, tracked deletion, suspect secrets, mismatched approval, fetch/push failure, divergence, or simultaneous local and remote changes.
- Prevent concurrent runs and check the actual staged paths and blobs before commit. Do not use automatic merge, reset, clean, or force push.
- Test isolated local-remote cases before enabling the existing task. Keep an empty approval manifest until actual files are reviewed.
- Record task state, test commands, and the first real execution result.

## Current result

The existing three-hour task was re-enabled without changing its action or cadence. Its scheduled user context initialized an empty approval manifest under `%LOCALAPPDATA%\AleFrontier\auto-snapshot\approved.json`. Isolated regression tests passed (9 cases). A manual Task Scheduler execution at 2026-11-10 22:23:23 KST returned 1 after the staged-change gate blocked it. HEAD and origin/main were both `4b5eeb52952f5bfefcf63e5c24cf219f26d33cca`; all seven staged paths and `stash@{0}` remained. No push occurred. The next regular run was scheduled for 23:06:06 KST. The task must not push until staging is resolved and exact reviewed files are listed in the approval manifest. An initial limited-environment `verify.ps1` run failed because Git could not create a Windows signal pipe while setting up nine isolated tests; the same full command then passed with approved execution rights (301 Python tests, Studio 18 plus 1 isolated). The harness check also passed.
