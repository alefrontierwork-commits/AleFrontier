# TASK: Three-device AI lab setup

## Goal

Build a verified development and execution environment across the research laptop, desktop, and PC2 without installing software on the wrong device.

## Scope

- Phase 1: Identify each machine, verify its actual hardware and existing tools, and record role-specific gaps.
- Later phases: Configure only the services needed for a concrete data/AI workflow, then test that workflow across the three machines.
- CLI and SSH connection work is deferred per the user's latest preference. Do not reopen the research laptop's disabled SSH service or firewall rule as part of this phase.

## Inputs and evidence

- The pasted three-PC design is a planning reference; its hardware specifications require local verification.
- Current host `성찬컴_1` is the research laptop, Samsung Galaxy Book6 Pro - PAMB: Intel Core Ultra X7 358H (16 cores/16 threads), Intel Arc B390, 31.4 GiB reported RAM, and C: 919 GiB total with 385 GiB free.
- On this laptop, WSL2 Ubuntu 26.04 runs as user `ahnse`; Python 3.14.4 and Git 2.53.0 work inside Ubuntu. Windows VS Code, Git, PostgreSQL 18, Docker Desktop, Codex CLI, and Claude CLI are present. Docker Desktop's engine was stopped during inspection. Ubuntu does not currently have Jupyter or pip; no packages have been installed for this task.
- The user confirmed the desktop is the separate connected device `성찬컴`. Its live hardware and WSL/Docker state remain unverified; the user will inspect that device. PC2's hardware claims in the pasted design also remain unverified.
- Existing `TASK-lab-bidirectional-sync-20261109.md` records three-PC text synchronization, so do not rebuild it without a new failure or changed requirement.

## Acceptance criteria

- [x] Confirm the current machine's role and measure its CPU, GPU, RAM, storage, and WSL state.
- [ ] Verify the desktop's actual CPU, GPU VRAM, RAM, storage, WSL, and Docker state on the desktop itself.
- [ ] Verify PC2's actual hardware and current role before assigning heavy workloads.
- [ ] Choose one concrete first workflow and install only its missing dependencies on the correct host.
- [ ] Run `scripts/harness_check.ps1` followed by `scripts/verify.ps1` after any code or operational change.

## Risk and authority

- Risk level: MEDIUM for inventory; HIGH for system installations, network listeners, database deployment, and external access.
- Software installation or service exposure must use official sources and follow the repository's explicit approval rule for high-risk actions.
- Do not record credentials, private keys, raw customer data, or pairing codes.

## Completion record

- Phase 1 inventory is in progress. No lab services have been installed or exposed by this task.
