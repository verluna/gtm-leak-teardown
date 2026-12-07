"""Citation-grounded B2B funnel and conversion leak auditor."""
from __future__ import annotations

from dataclasses import dataclass
from html.parser import HTMLParser


@dataclass(frozen=True)
class LeakFinding:
    code: str
    severity: str
    evidence: str
    recommendation: str


@dataclass(frozen=True)
class SurfaceScorecard:
    url: str
    score: int
    cta_count: int
    form_field_count: int
    has_mandatory_phone: bool
    has_calendar_embed: bool
    has_compliance_disclaimer: bool
    findings: tuple[LeakFinding, ...]


class _SurfaceHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.cta_elements: list[str] = []
        self.form_inputs: list[dict[str, str]] = []
        self.iframes_and_links: list[str] = []
        self.text_chunks: list[str] = []
        self._in_interactive: str | None = None
        self._current_text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag in ("a", "button"):
            self._in_interactive = tag
            self._current_text = []
            href = attr_map.get("href", "")
            if href:
                self.iframes_and_links.append(href.lower())
        elif tag in ("input", "select", "textarea"):
            itype = attr_map.get("type", "text").lower()
            if itype not in ("hidden", "submit", "button"):
                self.form_inputs.append(
                    {
                        "tag": tag,
                        "type": itype,
                        "name": attr_map.get("name", ""),
                        "required": "true" if "required" in attr_map else "false",
                    }
                )
        elif tag in ("iframe", "script"):
            src = attr_map.get("src", "")
            if src:
                self.iframes_and_links.append(src.lower())

    def handle_endtag(self, tag: str) -> None:
        if self._in_interactive == tag:
            label = " ".join("".join(self._current_text).split())
            if any(
                kw in label.lower()
                for kw in ("pilot", "demo", "book", "start", "preview", "trial", "get ")
            ):
                self.cta_elements.append(label)
            self._in_interactive = None
            self._current_text = []

    def handle_data(self, data: str) -> None:
        if self._in_interactive is not None:
            self._current_text.append(data)
        cleaned = data.strip()
        if cleaned:
            self.text_chunks.append(cleaned)


def audit_html_surface(url: str, html: str) -> SurfaceScorecard:
    parser = _SurfaceHTMLParser()
    parser.feed(html)
    full_text = " ".join(parser.text_chunks).lower()

    cta_count = len(parser.cta_elements)
    field_count = len(parser.form_inputs)
    mandatory_phone = any(
        (inp["type"] == "tel" or "phone" in inp["name"].lower()) and inp["required"] == "true"
        for inp in parser.form_inputs
    )
    calendar_embed = any(
        cal in link for link in parser.iframes_and_links for cal in ("cal.com", "calendly.com", "meetings.hubspot")
    )
    compliance_disclaimer = any(
        term in full_text
        for term in ("non-diagnostic", "training and education only", "not a medical device", "gdpr", "iso 27001")
    )

    score = 100
    findings: list[LeakFinding] = []

    if cta_count == 0:
        score -= 35
        findings.append(
            LeakFinding(
                code="NO_ACTION_CTA",
                severity="HIGH",
                evidence="0 buttons/links matched pilot/demo/book/trial action verbs.",
                recommendation="Add an above-the-fold fixed-scope pilot or 15-min demo CTA.",
            )
        )

    if field_count > 4:
        score -= 20
        findings.append(
            LeakFinding(
                code="HIGH_FORM_FRICTION",
                severity="MEDIUM",
                evidence=f"Detected {field_count} visible form inputs (>4 threshold).",
                recommendation="Trim intake form to 4 fields: First Name, Last Name, Work Email, Company.",
            )
        )

    if mandatory_phone:
        score -= 20
        findings.append(
            LeakFinding(
                code="MANDATORY_PHONE_GATE",
                severity="HIGH",
                evidence="Form contains a required phone/tel input field.",
                recommendation="Remove mandatory phone requirement on top-of-funnel pilot requests.",
            )
        )

    if not calendar_embed:
        score -= 15
        findings.append(
            LeakFinding(
                code="NO_INSTANT_CALENDAR",
                severity="MEDIUM",
                evidence="No Cal.com, Calendly, or HubSpot Meetings embed detected.",
                recommendation="Embed a 15-minute direct booking calendar after or alongside the 4-field form.",
            )
        )

    if not compliance_disclaimer:
        score -= 10
        findings.append(
            LeakFinding(
                code="MISSING_PROCUREMENT_SHIELD",
                severity="LOW",
                evidence="No explicit non-diagnostic / GDPR / ISO compliance disclaimer in page text.",
                recommendation="Add a clear regulatory/privacy scope disclaimer in the footer to speed EU legal review.",
            )
        )

    return SurfaceScorecard(
        url=url,
        score=max(0, score),
        cta_count=cta_count,
        form_field_count=field_count,
        has_mandatory_phone=mandatory_phone,
        has_calendar_embed=calendar_embed,
        has_compliance_disclaimer=compliance_disclaimer,
        findings=tuple(findings),
    )
