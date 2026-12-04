from y2026.day03 import CoordsParser, count_rotated_square, count_squares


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


def test_count_1_square():
    parser = CoordsParser()
    parser.feed_line("#...#\n")
    parser.feed_line(".....\n")
    parser.feed_line(".....")
    parser.feed_line(".....\n")
    parser.feed_line("#...#")
    assert count_squares(parser) == 1


def test_count_2_squares():
    parser = CoordsParser()
    parser.feed_line("#..#\n")
    parser.feed_line(".##.\n")
    parser.feed_line(".##.\n")
    parser.feed_line("#..#\n")
    assert count_squares(parser) == 2


def test_count_30_squares():
    parser = CoordsParser()
    parser.feed_line("#####\n")
    parser.feed_line("#####\n")
    parser.feed_line("#####\n")
    parser.feed_line("#####\n")
    parser.feed_line("#####\n")
    assert count_squares(parser) == 30


def test_count_1_rotated_square():
    parser = CoordsParser()
    parser.feed_line(".#...")
    parser.feed_line("....#")
    parser.feed_line(".....")
    parser.feed_line("#....")
    parser.feed_line("...#.")
    assert count_rotated_square(parser) == 1


def test_count_6_rotated_squares():
    parser = CoordsParser()
    parser.feed_line("..#....")
    parser.feed_line("....#..")
    parser.feed_line(".#....#")
    parser.feed_line("...#...")
    parser.feed_line("#....#.")
    parser.feed_line("..#....")
    parser.feed_line("....#..")
    assert count_rotated_square(parser) == 6


def test_count_196_rotated_squares():
    parser = CoordsParser()
    parser.feed_line("#######")
    parser.feed_line("#######")
    parser.feed_line("#######")
    parser.feed_line("#######")
    parser.feed_line("#######")
    parser.feed_line("#######")
    parser.feed_line("#######")
    total = count_squares(parser) + count_rotated_square(parser)
    assert total == 196
