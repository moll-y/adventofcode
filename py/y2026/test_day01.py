from y2026.day01 import top_k_frequent


def test_find_the_three_numbers_that_appear_more_often():
    assert top_k_frequent([0, 0, 1, 3, 2]) == [3, 4, 2]
    assert top_k_frequent([5, 0, 4, 0, 1]) == [0, 2, 4]
