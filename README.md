# Learnerly Engineering Skills

Canonical, reusable Codex skills for Learnerly repositories. Agent definitions and
shared project context live in the separate `learnerly-engineering-agents` and
`learnerly-engineering-context` repositories.

This is tooling for engineering workflows, not a product service. It adds no backend,
framework, cloud, container, or application code. The Instructor repository remains
unavailable; its inspection is intentionally still outstanding.

## Install

From this directory, run `python3 scripts/install_registry.py`. The installer copies
only the curated skills to `~/.agents/skills/` and agent TOMLs to `~/.codex/agents/`.
It never executes skill scripts. Run `python3 scripts/validate_registry.py` first.

The registry is the source of truth. Re-run installation explicitly after changes.

## Approval workflow

The orchestrator must create a versioned plan under `plans/pending/`, report its exact
ID, and wait for explicit approval before delegating or changing files. See
`governance/approval-policy.md`.
