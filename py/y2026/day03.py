from pathlib import Path

Point = tuple[int, int]


class CoordsParser:
    def __init__(self):
        self._coords: set[Point] = set()
        self._y = -1
        self._x = -1

    @property
    def grid(self) -> Point:
        return self._x + 1, self._y + 1

    @property
    def coords(self) -> frozenset[Point]:
        return frozenset(self._coords)

    def feed_line(self, line: str):
        self._y += 1
        for self._x, v in enumerate(line.strip("\n")):
            if v == "#":
                self._coords.add((self._x, self._y))


def count_squares(parser: CoordsParser) -> int:
    squares = 0
    for x, y in parser.coords:
        for i in range(x + 1, parser.grid[0]):
            d = i - x
            if (
                (x + d, y + d) in parser.coords
                and (x + d, y) in parser.coords
                and (x, y + d) in parser.coords
            ):
                squares += 1

    return squares


def count_rotated_square(parser: CoordsParser) -> int:
    rotated_squares = 0
    for x, y in parser.coords:
        for i in range(x + 1, parser.grid[0]):
            for j in range(y + 1, parser.grid[1]):
                if (i, j) in parser.coords:
                    p_b = (x + j - y, x - i + y)
                    p_c = (i + j - y, x - i + j)
                    if p_b in parser.coords and p_c in parser.coords:
                        rotated_squares += 1

    return rotated_squares


if __name__ == "__main__":
    parser = CoordsParser()

    with open(
        Path(__file__).parent / "inputs/day03.txt", "r", encoding="utf-8"
    ) as file:
        for line in file:
            parser.feed_line(line)

    # part 1
    # print: 283
    print(count_squares(parser))

    # part 2
    # print: 947
    print(count_squares(parser) + count_rotated_square(parser))
