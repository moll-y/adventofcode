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


def count_squares(coords: frozenset[Point], grid: Point) -> int:
    squares = 0
    for x, y in coords:
        for i in range(x + 1, grid[0]):
            d = i - x
            if (
                (x + d, y + d) in coords
                and (x + d, y) in coords
                and (x, y + d) in coords
            ):
                squares += 1

    return squares


if __name__ == "__main__":
    parser = CoordsParser()

    with open(
        Path(__file__).parent / "inputs/day03.txt", "r", encoding="utf-8"
    ) as file:
        for line in file:
            parser.feed_line(line)

    # part 1
    # print: 283
    print(count_squares(parser.coords, parser.grid))
