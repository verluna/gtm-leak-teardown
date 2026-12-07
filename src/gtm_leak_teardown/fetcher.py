"""Safe stdlib-only HTTP HTML fetcher with scheme validation and bounded reads."""
from __future__ import annotations

import urllib.parse
import urllib.request
from typing import Callable

MAX_HTML_BYTES = 2_000_000
HtmlFetcher = Callable[[str], str]


def validate_http_url(url: str) -> str:
    cleaned = (url or "").strip()
    parsed = urllib.parse.urlparse(cleaned)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Only valid http:// or https:// URLs are allowed, got: {url!r}")
    return cleaned


def fetch_html(url: str, *, timeout: float = 10.0) -> str:
    safe_url = validate_http_url(url)
    req = urllib.request.Request(
        safe_url,
        headers={
            "User-Agent": "Verluna-GTM-Leak-Auditor/0.2 (+https://github.com/verluna/gtm-leak-teardown)",
            "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read(MAX_HTML_BYTES)
        charset = resp.headers.get_content_charset() or "utf-8"
        return raw.decode(charset, errors="replace")
