# Spec: Live URL Fetcher & Multi-Competitor Leak Scorecard CLI

- **Status:** Implemented
- **Owner:** Tolga Oral (@MonetixPayne)
- **Bead ID:** `bd-002`

## 1. Intent (What & Why)
Turn `gtm-leak-teardown` from a single-HTML parser into a runnable CLI that audits a target B2B landing page against 1–5 competitors and outputs an executive Markdown Conversion Leak Scorecard with exact DOM evidence citations — keeping `dependencies = []` (100% Python stdlib).

## 2. Non-Goals (Out of Scope)
- No Playwright/headless browser runtime dependency (stdlib `urllib.request` only; optional JS-rendered scraping stays out of scope for v0.2).
- No live network calls inside `pytest` (all tests inject deterministic mock HTML fetchers).

## 3. Technical Plan
- **Affected modules:**
  - New: `src/gtm_leak_teardown/fetcher.py` (bounded stdlib HTTP fetcher, max 2 MB, timeout, clean error handling)
  - New: `src/gtm_leak_teardown/report.py` (multi-competitor comparison table + DOM-cited action plan generator)
  - New: `src/gtm_leak_teardown/cli.py` (`python -m gtm_leak_teardown.cli --target ... --competitor ... --out ...`)
  - New: `tests/test_cli_and_report.py` (offline tests verifying comparison scoring, DOM evidence citations, fetch failures, and Markdown output)
- **Security & compliance invariants checked:**
  - Only `http://` and `https://` URLs allowed (rejects `file://` or unknown schemes).
  - Bounded response read (`MAX_HTML_BYTES = 2_000_000`).

## 4. Granular Tasks
- [x] Implement `fetcher.py` with scheme validation and 2 MB cap
- [x] Implement `report.py` and `cli.py`
- [x] Add offline unit tests in `tests/test_cli_and_report.py`
- [x] Update `README.md` and `.beads/tasks.jsonl`

## 5. Verification
```bash
pytest -v
```
