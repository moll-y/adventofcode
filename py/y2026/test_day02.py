from y2026.day02 import distance


def test_distance():
    assert distance("obbvb") == 16
    assert distance("vbgyor") == 30
    assert distance("vvvvvv") == 35
