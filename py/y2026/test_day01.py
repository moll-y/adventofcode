from y2026.day01 import bot_k_frequent, top_k_frequent


def test_find_top_three_numbers():
    assert top_k_frequent([0, 0, 1, 3, 2]) == [3, 4, 2]
    assert top_k_frequent([5, 0, 4, 0, 1]) == [0, 2, 4]


def test_find_bot_three_numbers():
    assert bot_k_frequent([0, 0, 1, 3, 2]) == [2, 4, 3]
    assert bot_k_frequent([5, 0, 4, 0, 1]) == [4, 2, 0]
