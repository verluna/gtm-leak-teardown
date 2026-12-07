"""Tests for conversion surface leak auditor."""
from gtm_leak_teardown.auditor import audit_html_surface


def test_leaking_b2b_page_flags_missing_cta_and_mandatory_phone() -> None:
    leaking_html = """
    <html><body>
      <h1>Virtual Surgical Platform</h1>
      <form>
        <input name="first_name" required>
        <input name="last_name" required>
        <input name="email" type="email" required>
        <input name="phone" type="tel" required>
        <input name="company" required>
        <input name="job_title">
        <textarea name="message"></textarea>
        <button type="submit">Submit</button>
      </form>
    </body></html>
    """
    card = audit_html_surface("https://example-medtech.de/contact", leaking_html)
    codes = {f.code for f in card.findings}
    assert card.score <= 30
    assert "NO_ACTION_CTA" in codes
    assert "HIGH_FORM_FRICTION" in codes
    assert "MANDATORY_PHONE_GATE" in codes
    assert "NO_INSTANT_CALENDAR" in codes


def test_optimized_pilot_page_scores_100() -> None:
    clean_html = """
    <html><body>
      <h1>30-Day Virtual Bio-Skills Pilot</h1>
      <a href="#pilot-form">Book 15-Min Pilot Preview</a>
      <form id="pilot-form">
        <input name="first_name" required>
        <input name="last_name" required>
        <input name="work_email" type="email" required>
        <input name="company" required>
      </form>
      <iframe src="https://cal.com/medtech/15min"></iframe>
      <footer>For surgical training and education only. Non-diagnostic software; GDPR compliant.</footer>
    </body></html>
    """
    card = audit_html_surface("https://example-medtech.de/pilot", clean_html)
    assert card.score == 100
    assert card.findings == ()
