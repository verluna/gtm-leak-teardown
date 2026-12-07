# gtm-leak-teardown — Constitution

Non-negotiable engineering and domain invariants. All specs, PRs, and agent sessions must uphold these rules.

## Core Invariants
- Keep runtime `dependencies = []` (Python >=3.11 stdlib only) unless explicitly approved.
- Every audit finding must be deterministic and backed by an explicit DOM evidence citation.
- Keep scoring thresholds transparent and covered by unit tests.

## Workflow Discipline
1. **Spec before code** for any multi-file feature or schema change (use `specs/TEMPLATE.md`).
2. **Deterministic verification** — every PR must pass CI (Pytest).
3. **Minimal diff & isolated scope** — keep PRs focused; log discovered side-issues in `.beads/tasks.jsonl`.
4. **Zero secret leakage** — never commit credentials, tokens, or real customer PII.
