"""Tests for resolve_overlaps covering various span relationships."""

from dataclasses import dataclass

from veilmark.detectors import resolve_overlaps


@dataclass(frozen=True)
class Span:
    start: int
    end: int
    kind: str = "secret"


def test_nested_span_keeps_outer():
    spans = [Span(0, 10), Span(2, 5)]
    assert resolve_overlaps(spans) == [Span(0, 10)]


def test_partial_overlap_tie_keeps_earlier():
    # Both spans have same length (6), overlap partially.
    spans = [Span(0, 6), Span(4, 10)]
    assert resolve_overlaps(spans) == [Span(0, 6)]


def test_adjacent_spans_are_all_kept():
    spans = [Span(0, 5), Span(5, 10), Span(10, 15)]
    assert resolve_overlaps(spans) == [Span(0, 5), Span(5, 10), Span(10, 15)]


def test_disjoint_spans_sorted_by_start():
    spans = [Span(10, 12), Span(0, 2), Span(5, 7)]
    assert resolve_overlaps(spans) == [Span(0, 2), Span(5, 7), Span(10, 12)]


def test_later_longer_span_replaces_earlier():
    spans = [Span(0, 5), Span(2, 9)]
    assert resolve_overlaps(spans) == [Span(2, 9)]
