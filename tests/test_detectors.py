"""Tests for veilmark.detectors."""

from dataclasses import dataclass

from veilmark.detectors import resolve_overlaps


@dataclass(frozen=True)
class Span:
    start: int
    end: int
    kind: str = "secret"


def test_empty_input() -> None:
    assert resolve_overlaps([]) == []


def test_non_overlapping_spans_are_sorted_by_start() -> None:
    spans = [Span(10, 12), Span(0, 3), Span(5, 7)]
    assert resolve_overlaps(spans) == [Span(0, 3), Span(5, 7), Span(10, 12)]


def test_overlapping_shorter_span_is_dropped() -> None:
    spans = [Span(0, 10), Span(2, 5)]
    assert resolve_overlaps(spans) == [Span(0, 10)]


def test_longer_span_wins_when_it_starts_later() -> None:
    spans = [Span(0, 5), Span(3, 12)]
    assert resolve_overlaps(spans) == [Span(3, 12)]


def test_earlier_span_wins_on_length_tie() -> None:
    spans = [Span(0, 5), Span(3, 8)]
    assert resolve_overlaps(spans) == [Span(0, 5)]


def test_same_start_longer_span_wins() -> None:
    spans = [Span(0, 3), Span(0, 8)]
    assert resolve_overlaps(spans) == [Span(0, 8)]


def test_adjacent_spans_do_not_overlap() -> None:
    spans = [Span(0, 5), Span(5, 9)]
    assert resolve_overlaps(spans) == [Span(0, 5), Span(5, 9)]


def test_chain_of_overlaps_keeps_longest() -> None:
    spans = [Span(0, 4), Span(2, 9), Span(5, 7)]
    assert resolve_overlaps(spans) == [Span(2, 9)]
