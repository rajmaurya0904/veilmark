"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import veilmark


def test_version_is_set() -> None:
    assert veilmark.__version__
