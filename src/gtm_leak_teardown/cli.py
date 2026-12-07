"""CLI entrypoint for gtm-leak-teardown competitive funnel audits."""
from __future__ import annotations

import argparse
from pathlib import Path

from gtm_leak_teardown.report import audit_competitive_set, render_markdown_scorecard


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit a B2B target URL against competitors for conversion leaks.")
    parser.add_argument("--target", required=True, help="Target company landing/demo URL (https://...)")
    parser.add_argument("--competitor", action="append", default=[], help="Competitor URL (repeatable)")
    parser.add_argument("--out", default="", help="Optional path to save the Markdown scorecard")
    args = parser.parse_args()

    target_card, comp_cards = audit_competitive_set(args.target, args.competitor)
    md = render_markdown_scorecard(target_card, comp_cards)
    print(md)
    if args.out:
        Path(args.out).write_text(md, encoding="utf-8")


if __name__ == "__main__":
    main()
