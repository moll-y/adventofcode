from y2026.day02 import distance, rearrange


def test_distance():
    assert distance("obbvb") == 16
    assert distance("vbgyor") == 30
    assert distance("vvvvvv") == 35


def test_rearrange():
    assert rearrange("rybryb") == "rrbbyy"
    assert rearrange("vrvbvg") == "rvvvbg"
