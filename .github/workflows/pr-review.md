---
on:
  pull_request:
    types: [opened, synchronize, reopened]

engine: gemini

permissions:
  contents: read
  issues: read
  pull-requests: read

tools:
  github:
    toolsets: [default]

network: defaults

safe-outputs:
  threat-detection:
    engine: false
  add-comment:
    max: 1
  create-pull-request-review-comment:
    max: 8
---

# Automated PR Review (gtm-leak-teardown)

Review this pull request against `AGENTS.md` and `specs/CONSTITUTION.md` before human review.

## Priority Invariants to Verify
- Deterministic conversion-leak audit checks backed by explicit DOM evidence citations.
- Accurate form friction, mandatory phone gate, scheduling widget, bridging pilot, and EU compliance checks.
- Zero runtime dependencies and no flaky live-network calls in unit tests.

## Review Instructions
1. Read `AGENTS.md`, `specs/CONSTITUTION.md`, and the pull request diff.
2. Focus strictly on high-signal issues:
   - Domain/security invariant regressions
   - Logic bugs, edge cases, or missing unit tests in `tests/`
   - Unapproved runtime dependencies in `pyproject.toml` or secret/PII leakage
3. Ignore trivial formatting/style nitpicks.
4. Use `create-pull-request-review-comment` only for concrete, actionable line-level findings (include a brief fix suggestion).
5. Post one concise summary via `add-comment` categorizing findings as **Blocking**, **Suggestions**, or **Looks Good**.
