# gtm-leak-teardown — Agent Operating Guide

Deterministic, citation-grounded B2B funnel, pricing & conversion-leak auditor with exact DOM evidence citations.

## Stack & Environment
- **Language:** Python >= 3.11 (stdlib-only runtime; `dependencies = []`)
- **Test Runner:** `pytest>=8.0` (`pythonpath = ["src"]`, `testpaths = ["tests"]`)

## Executable Commands
- **Install Dev Deps:** `pip install -e ".[dev]"` (or `pip install pytest`)
- **Run Tests:** `pytest -v`
- **Single Test:** `pytest -v -k "<test_name>"`

## Repository Map
- `src/gtm_leak_teardown/auditor.py` — Conversion leak checks (above-the-fold CTA, form friction/phone gates, instant scheduling widgets, bridging pilot offer clarity, EU regulatory/procurement disclaimers).
- `tests/test_auditor.py` — Deterministic DOM audit & citation verification tests.
- `specs/CONSTITUTION.md` — Non-negotiable engineering & domain invariants.
- `specs/TEMPLATE.md` — Spec-Driven Development template for non-trivial changes.
- `.beads/tasks.jsonl` — Git-backed task & dependency ledger for multi-session continuity.

## Working Agreements & Boundaries
### Always Do
- Keep runtime `dependencies = []` (Python >=3.11 stdlib only) unless explicitly approved.
- Every audit finding must be deterministic and backed by an explicit DOM evidence citation.
- Keep scoring thresholds transparent and covered by unit tests.
- Write or update unit tests in `tests/` for every behavioral change or bug fix.
- Log out-of-scope bugs or follow-up work in `.beads/tasks.jsonl` rather than expanding PR scope.

### Ask First
- Adding any new third-party dependency to `pyproject.toml`.
- Changing public module APIs, CLI flags, or SQL/ledger schemas.
- Modifying `.github/workflows/*.md` or `.lock.yml` permissions/safe-outputs.

### Never Do
- Never commit scraped proprietary HTML dumps containing private customer data.
- Never introduce flaky live-network dependencies into unit tests.
- Never add third-party runtime dependencies without approval.

## Definition of Done
Before opening or updating a PR, run and verify all checks pass:
1. `pytest -v`
