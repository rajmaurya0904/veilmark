"""Default replacement strings per redaction kind.

Each kind maps to a short, unambiguous placeholder that makes it obvious in a
shared log what was removed without revealing anything about the original value.
"""

from __future__ import annotations

#: Default replacement string for each known redaction kind.
REPLACEMENTS: dict[str, str] = {
    "secret": "[REDACTED-SECRET]",
    "token": "[REDACTED-TOKEN]",
    "email": "[REDACTED-EMAIL]",
    "path": "[REDACTED-PATH]",
    "phone": "[REDACTED-PHONE]",
    "credit_card": "[REDACTED-CARD]",
    "ip_address": "[REDACTED-IP]",
    "url": "[REDACTED-URL]",
    "ssn": "[REDACTED-SSN]",
}

#: Fallback used for kinds that are not in :data:`REPLACEMENTS`.
DEFAULT_REPLACEMENT = "[REDACTED]"


def replacement_for(kind: str) -> str:
    """Return the default replacement string for *kind*.

    Unknown kinds fall back to :data:`DEFAULT_REPLACEMENT` so callers never
    get an empty or missing placeholder.
    """
    return REPLACEMENTS.get(kind, DEFAULT_REPLACEMENT)