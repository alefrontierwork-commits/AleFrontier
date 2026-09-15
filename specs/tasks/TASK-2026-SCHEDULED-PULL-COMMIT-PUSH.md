# Scheduled pull, commit, push

## Goal and scope

Change the existing user-authorized three-hour Windows snapshot from commit/push
to pull/commit/push. Keep its identity, cadence, launcher and staging scope.
No immediate production synchronization is required by this configuration change.

## Acceptance criteria

- Pull precedes the snapshot; tracked edits are restored before staging.
- Pull/restore conflicts and interrupted Git operations stop commit/push.
- No rebase, force push, destructive reset or automatic conflict resolution.
- Isolated local-remote regressions and Harness/full verification pass.
- Confirm the registered task calls this script every PT3H.

## Risk and authority

The user explicitly authorized recurring pull/commit/push. Test with synthetic
local repositories; preserve all pre-existing workspace changes. A snapshot
is a backup operation, not product verification or release approval.

## Results

- Existing Windows task XML confirms PT3H, IgnoreNew and the existing CMD launcher.
- Script change is active through the existing launcher; scheduler identity,
  PT3H interval, login/power conditions and IgnoreNew remain unchanged.
- `pytest test_auto_commit_snapshot.py`: 5 passed in 12.49s using isolated local
  remotes. Covers dirty tracked/untracked files, divergent commits, no-op repeat,
  merge conflict, autostash restoration conflict, untracked collision, failed pull.
- `scripts/harness_check.ps1`: 10 required artifacts and policy links verified.
- `git diff --check` on modified tracked Git script/docs: exit 0.
- Initial focused/full sandbox runs failed with WinError 5 on temporary folders;
  approved runs overcame that access limitation.
- Full `scripts/verify.ps1` with `ALEFRONTIER_RUN_PC_QWEN_SMOKE=1`:
  203 passed, 1 failed in 30.30s. Existing Studio navigation failed creating a
  second Tk interpreter (cannot read existing ttk/notebook.tcl).
- Diagnostic GUI pair reproduced the issue (1 passed, 1 failed); navigation alone
  passed in 1.17s. Explicit object cleanup made the pair pass (2 passed in 1.39s),
  but full verification still failed (203 passed, 1 failed in 27.93s,
  TclError: invalid command name tcl_findLibrary). Cleanup was reverted because
  it did not resolve the full-suite failure. Production Studio code is unchanged.
- Suspected cause: process-global Tcl/Tk state across tests; not confirmed.
  Stop further GUI repair attempts under the three-failure rule; human review
  of test isolation/runtime is required before another repair attempt.
- Status: HOLD for completion because full verification is not green. Requested
  scheduled behavior is configured, but not declared fully verified. No immediate
  production pull/commit/push was invoked; recurring operation remains authorized.
