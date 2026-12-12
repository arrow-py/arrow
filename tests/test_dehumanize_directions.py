import pytest

import arrow


def test_dehumanize_rejects_conflicting_directions():
    arw = arrow.get(2026, 1, 1, 12)

    with pytest.raises(ValueError, match="conflicting time directions"):
        arw.dehumanize("in 2 hours ago")


@pytest.mark.parametrize(
    "phrase, hours", [("in 2 hours", 2), ("2 hours ago", -2), ("just now", 0)]
)
def test_dehumanize_accepts_unambiguous_input(phrase, hours):
    arw = arrow.get(2026, 1, 1, 12)

    assert arw.dehumanize(phrase) == arw.shift(hours=hours)
