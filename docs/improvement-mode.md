# Improvement Mode (design proposal)

Opt-in idle-time engineering sessions inspired by Hermes-style skill development. The goal is measurable improvements to AURORA software, not retraining model weights.

## Session controls
- Start manually or after a user-selected idle period; default off. Pause on user activity, low battery, thermal pressure, or resource contention. Respect sleep and shutdown.
- Eco / Balanced / Maximum presets, with adjustable CPU, RAM, GPU, disk, temperature, time, and network budgets. Maximum never disables thermal protection or permission checks.
- Model/API spending defaults to zero; paid work requires an explicit cap and authorized provider. No background billing surprises.
- Stop button, live progress, checkpoint and resume. A hard session deadline prevents unlimited loops.

## Engineering loop
1. Observe system health, logs (redacted), test failures, and baseline performance.
2. Prioritize tasks in a bounded queue. Generate candidate patches and tests in disposable worktrees or VMs, without production secrets or privileged access.
3. Run independent regression, security, compatibility and repeatable performance tests against the baseline. Reject regressions, flaky results and unverified claims. Keep evaluation and permission rules outside the agent's mutable code.
4. Store evidence, diffs, provenance and resource usage. Open reviewable changes; do not merge or deploy by default.
5. Optionally apply narrowly allowlisted, reversible, low-risk changes under explicit policy. Require separate human approval for privileged actions, drivers, kernel, boot, network exposure, security controls, dependencies and sensitive data access.
6. Verify health after deployment; roll back on failed checks. Keep last-known-good boot and recovery independent of the agent.
7. Record useful lessons in a versioned skill registry. Never grant new capabilities, alter approval rules or bypass budgets automatically.

## Morning report
Show tasks attempted, passed/failed tests, measured before/after values, rejected patches, proposed changes, any approved deployments, rollback status, compute/energy estimates and actual provider costs where available. Report uncertainty rather than claim improvement without evidence.

## Acceptance criteria
Idle detection and pause, hard deadline and resource enforcement, zero-spend default, sandbox isolation, stale-plan rejection, independent tests, approval gate and recovery tests must pass before enabling unattended sessions. Driver experiments remain VM/lab-only until hardware-specific validation and approval.

Status: proposed; no unattended execution is implemented in v0.1.
