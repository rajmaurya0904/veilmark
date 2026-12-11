# Shared helpers for redaction detectors.

from __future__ import annotations

from typing import Any


def resolve_overlaps(spans: list[Any]) -> list[Any]:
    """Resolve overlapping spans.

    Spans are sorted by start position. When two spans overlap, the longer
    span wins; on a tie, the earlier span wins.

    Each span must expose ``start`` and ``end`` attributes (e.g. a
    ``Redaction`` dataclass or a simple named tuple).
    """
    if not spans:
        return []

    ordered = sorted(spans, key=lambda s: (s.start, s.end))
    kept: list[Any] = []
    for span in ordered:
        if kept and span.start < kept[-1].end:
            # Overlap: keep the longer span; on a tie keep the earlier one.
            if span.end - span.start > kept[-1].end - kept[-1].start:
                kept[-1] = span
            continue
        kept.append(span)
    return kept