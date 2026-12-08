from y2026.day04 import comp, shortest_sequence


def test_shortest_sequence_with_known_colors():
    assert shortest_sequence(["r", "g", "b", "r", "g", "b", "r", "g", "b", "r"]) == 3
    assert shortest_sequence(["b", "v", "b", "g", "b", "v", "b", "g"]) == 4
    assert shortest_sequence(["b", "b", "b", "b", "b", "b", "b", "b"]) == 1


def test_comp_mismatch_returns_false():
    seq = ["?", "?", "b", "g"]
    assert not comp(seq, ["?", "v", "c", "g"])


def test_comp_match_returns_true_and_fills_wildcards():
    seq = ["o", "?", "?", "v", "?"]
    assert comp(seq, ["?", "?", "y"])
    assert seq == ["o", "?", "y", "v", "?"]


def test_shortest_sequence_with_unknown_colors():
    assert shortest_sequence(["?", "r", "v"]) == 2
    assert shortest_sequence(["o", "?", "?", "v", "?", "?", "?", "y"]) == 5
    assert shortest_sequence(["?", "?", "b", "g", "?", "v", "?", "?"]) == 4
    assert shortest_sequence(["?", "?", "b", "?", "?", "?", "?", "?"]) == 1
    assert shortest_sequence(["?", "?"]) == 1
    assert shortest_sequence(["g", "?", "y"]) == 3
    assert shortest_sequence(["v", "b", "?", "y"]) == 4
    assert (
        shortest_sequence(
            [
                "r",
                "r",
                "o",
                "?",
                "?",
                "?",
                "g",
                "?",
                "g",
                "?",
                "?",
                "?",
                "?",
                "?",
                "r",
                "?",
                "?",
                "?",
                "?",
                "?",
                "?",
                "?",
                "g",
                "?",
                "?",
                "?",
                "y",
                "y",
                "?",
                "v",
                "?",
                "o",
                "?",
                "?",
                "?",
                "v",
                "b",
                "?",
                "g",
                "?",
                "?",
                "?",
                "y",
                "?",
                "?",
                "v",
                "?",
                "o",
                "r",
                "?",
                "?",
                "?",
                "?",
                "r",
                "?",
                "o",
                "?",
                "?",
                "?",
                "?",
                "?",
                "?",
                "?",
                "?",
                "r",
                "?",
                "?",
                "v",
                "?",
                "r",
            ]
        )
        == 16
    )
