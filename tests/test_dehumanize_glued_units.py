# vim:ts=4 sw=4 expandtab softtabstop=4
"""Dehumanize tests for units that are written without a separator."""

import arrow


def test_glued_units():
    """Chinese and Japanese write each unit right after the previous one."""

    arw = arrow.Arrow(2023, 1, 1, 12, 0, 0)

    assert arw.dehumanize("2\u5c0f\u65f65\u5206\u949f\u524d", locale="zh") == arw.shift(
        hours=-2, minutes=-5
    )
    assert arw.dehumanize(
        "1\u59292\u5c0f\u65f63\u5206\u949f\u524d", locale="zh"
    ) == arw.shift(days=-1, hours=-2, minutes=-3)
    assert arw.dehumanize(
        "2\u5c0f\u66425\u5206\u9418\u5f8c", locale="zh-tw"
    ) == arw.shift(hours=2, minutes=5)
    assert arw.dehumanize("2\u6642\u95935\u5206\u524d", locale="ja") == arw.shift(
        hours=-2, minutes=-5
    )


def test_unit_inside_longer_unit_name():
    """A unit name that is a suffix of another unit name must not match alone."""

    arw = arrow.Arrow(2012, 2, 18, 1, 52, 0)

    assert arw.dehumanize("tydzie\u0144 temu", locale="pl") == arw.shift(weeks=-1)


def test_issue_1415_examples():
    """The three phrases from the report, one of which already worked."""

    start = arrow.get("2025-01-01T00:00:00Z")

    assert (
        start.dehumanize("2\u5c0f\u65f63\u5206\u949f\u540e", locale="zh-cn").format(
            "HH:mm"
        )
        == "02:03"
    )
    assert (
        start.dehumanize("2\u5c0f\u65f6 3\u5206\u949f\u540e", locale="zh-cn").format(
            "HH:mm"
        )
        == "02:03"
    )
    assert (
        start.dehumanize("2\u5c0f\u65f630\u5206\u949f\u540e", locale="zh-cn").format(
            "HH:mm"
        )
        == "02:30"
    )
