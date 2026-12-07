# gtm-leak-teardown

Deterministic + citation-grounded B2B conversion leak auditor. Built to diagnose why B2B landing pages bleed outbound pipeline before a single euro is spent scaling cold traffic.

## What It Audits (With Exact DOM Evidence)

1. **Above-the-Fold CTA Presence:** Flags homepages and `/demo` surfaces with zero clear conversion actions.
2. **Form Friction & Mandatory Phone Gates:** Counts visible input fields (`>4` fields penalty) and detects required `tel` / `phone` inputs that depress mid-market B2B conversion rates.
3. **Instant Scheduling Availability:** Detects embedded scheduling widgets (`cal.com`, `calendly.com`, `hubspot.com/meetings`).
4. **Bridging Pilot / Fixed-Price Offer Clarity:** Checks whether concrete pilot/entry SKUs exist vs. opaque `"Contact Sales"` walls.
5. **Regulatory & Procurement Shielding:** Checks for explicit non-diagnostic / GDPR / compliance scope disclaimers that prevent multi-month EU legal stalls.

## Quickstart

```bash
pip install pytest
pytest -v

# Run a live competitive conversion leak teardown (stdlib-only)
PYTHONPATH=src python3 -m gtm_leak_teardown.cli \
  --target https://example.com/contact \
  --competitor https://peer1.com/demo \
  --out teardown.md
```
