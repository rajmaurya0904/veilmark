"""Tests for veilmark.replacements."""

from veilmark.replacements import DEFAULT_REPLACEMENT, REPLACEMENTS, replacement_for


def test_every_known_kind_has_non_empty_replacement() -> None:
    assert REPLACEMENTS
    for kind, value in REPLACEMENTS.items():
        assert value, kind
        assert replacement_for(kind) == value


def test_required_kinds_present() -> None:
    for kind in ("secret", "token", "email", "path", "phone", "credit_card"):
        assert replacement_for(kind)


def test_unknown_kind_falls_back_safely() -> None:
    assert replacement_for("no-such-kind") == DEFAULT_REPLACEMENT
    assert replacement_for("") == DEFAULT_REPLACEMENT
