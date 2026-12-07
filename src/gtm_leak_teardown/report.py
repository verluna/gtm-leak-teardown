"""Multi-competitor conversion leak scorecard Markdown generator."""
from __future__ import annotations

from gtm_leak_teardown.auditor import SurfaceScorecard, audit_html_surface
from gtm_leak_teardown.fetcher import HtmlFetcher, fetch_html


def audit_competitive_set(
    target_url: str,
    competitor_urls: list[str],
    *,
    fetcher: HtmlFetcher = fetch_html,
) -> tuple[SurfaceScorecard, list[SurfaceScorecard]]:
    target_html = fetcher(target_url)
    target_card = audit_html_surface(target_url, target_html)
    comp_cards = [audit_html_surface(u, fetcher(u)) for u in competitor_urls]
    return target_card, comp_cards


def render_markdown_scorecard(
    target: SurfaceScorecard,
    competitors: list[SurfaceScorecard],
) -> str:
    all_cards = [("Target", target)] + [(f"Peer {i + 1}", c) for i, c in enumerate(competitors)]
    lines: list[str] = [
        "# B2B Conversion Leak & Competitive Funnel Teardown",
        "",
        "| Role | URL | Score | CTAs | Form Fields | Mandatory Phone | Instant Calendar | Compliance Shield |",
        "|---|---|---:|---:|---:|---|---|---|",
    ]
    for role, c in all_cards:
        lines.append(
            f"| **{role}** | `{c.url}` | **{c.score}/100** | `{c.cta_count}` | `{c.form_field_count}` | "
            f"{'YES (Leak)' if c.has_mandatory_phone else 'No'} | "
            f"{'Yes' if c.has_calendar_embed else 'No'} | "
            f"{'Yes' if c.has_compliance_disclaimer else 'No'} |"
        )

    lines.extend(["", "## Target Surface Findings (DOM-Cited Evidence)", ""])
    if not target.findings:
        lines.append("- No conversion leaks detected on the audited target surface.")
    else:
        for f in target.findings:
            lines.append(f"- **[{f.severity}] `{f.code}`**: {f.evidence} -> *Fix:* {f.recommendation}")

    if competitors:
        better_peers = [c for c in competitors if c.score > target.score]
        lines.extend(["", "## Competitive Gap Summary", ""])
        if better_peers:
            best = max(better_peers, key=lambda x: x.score)
            lines.append(
                f"- Highest-scoring peer `{best.url}` scores **{best.score}/100** vs. target **{target.score}/100** "
                f"(+{best.score - target.score} pts)."
            )
        else:
            lines.append(f"- Target `{target.url}` matches or outperforms all {len(competitors)} audited peers.")

    return "\n".join(lines) + "\n"
