from y2026.day03 import CoordsParser, count_squares


def test_parse_coordinates():
    parser = CoordsParser()
    parser.feed_line("#...#\n")
    parser.feed_line(".....\n")
    parser.feed_line(".....\n")
    parser.feed_line(".....\n")
    parser.feed_line("#...#\n")
    parser.feed_line(".#..#\n")
    parser.feed_line(".....\n")
    parser.feed_line(".....\n")
    parser.feed_line(".#..#\n")
    parser.feed_line(".....\n")
    assert parser.grid == (5, 10)
    assert parser.coords == {
        (0, 0),
        (4, 0),
        (0, 4),
        (4, 4),
        (1, 5),
        (4, 5),
        (1, 8),
        (4, 8),
    }


def test_count_one_square():
    parser = CoordsParser()
    parser.feed_line("#...#\n")
    parser.feed_line(".....\n")
    parser.feed_line(".....")
    parser.feed_line(".....\n")
    parser.feed_line("#...#")
    assert count_squares(parser.coords, parser.grid) == 1


def test_count_two_squares():
    parser = CoordsParser()
    parser.feed_line("#..#\n")
    parser.feed_line(".##.\n")
    parser.feed_line(".##.\n")
    parser.feed_line("#..#\n")
    assert count_squares(parser.coords, parser.grid) == 2


def test_count_thirty_squares():
    parser = CoordsParser()
    parser.feed_line("#####\n")
    parser.feed_line("#####\n")
    parser.feed_line("#####\n")
    parser.feed_line("#####\n")
    parser.feed_line("#####\n")
    assert count_squares(parser.coords, parser.grid) == 30
