"""Offline unit tests for URL validation, competitive comparison, and Markdown scorecard rendering."""
import pytest

from gtm_leak_teardown.fetcher import validate_http_url
from gtm_leak_teardown.report import audit_competitive_set, render_markdown_scorecard


def test_validate_http_url_rejects_non_http_schemes() -> None:
    assert validate_http_url("https://acme.de/pilot") == "https://acme.de/pilot"
    with pytest.raises(ValueError):
        validate_http_url("file:///etc/passwd")
    with pytest.raises(ValueError):
        validate_http_url("javascript:alert(1)")


def test_competitive_set_audit_and_markdown_scorecard() -> None:
    pages = {
        "https://target.de/contact": """
            <html><body>
              <h1>Contact Us</h1>
              <form>
                <input name="first" required><input name="last" required>
                <input name="email" type="email" required><input name="phone" type="tel" required>
                <input name="company" required>
                <button type="submit">Send</button>
              </form>
            </body></html>
        """,
        "https://peer.com/pilot": """
            <html><body>
              <a href="#book">Book 15-Min Pilot Preview</a>
              <form>
                <input name="first" required><input name="email" type="email" required>
              </form>
              <iframe src="https://cal.com/peer/15min"></iframe>
              <footer>Non-diagnostic training software. GDPR compliant.</footer>
            </body></html>
        """,
    }
    target, peers = audit_competitive_set(
        "https://target.de/contact",
        ["https://peer.com/pilot"],
        fetcher=lambda u: pages[u],
    )
    assert target.score < peers[0].score
    assert peers[0].score == 100

    md = render_markdown_scorecard(target, peers)
    assert "MANDATORY_PHONE_GATE" in md
    assert "NO_ACTION_CTA" in md
    assert "Highest-scoring peer `https://peer.com/pilot` scores **100/100**" in md
