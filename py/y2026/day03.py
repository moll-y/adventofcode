from pathlib import Path

Point = tuple[int, int]


class CoordsParser:
    def __init__(self):
        self._coords: set[Point] = set()
        self._y = -1
        self._x = -1

    @property
    def coords(self) -> set[Point]:
        return self._coords

    def feed_line(self, line: str):
        self._y += 1
        for self._x, v in enumerate(line.strip("\n")):
            if v == "#":
                self._coords.add((self._x, self._y))


def count_squares(coords: set[Point]) -> int:
    count = 0
    for x, y in coords:
        for i, j in coords:
            dx = i - x
            dy = j - y
            if (
                dx > 0
                and dy == 0
                and (x + dx, y) in coords
                and (x, y + dx) in coords
                and (x + dx, y + dx) in coords
            ):
                count += 1

    return count


def count_rotated_squares(coords: set[Point]) -> int:
    count = 0
    for x, y in coords:
        for i, j in coords:
            dx = i - x
            dy = j - y
            if dx > 0 and dy > 0:
                a = (x + dy, y - dx)
                b = (i + dy, j - dx)
                if a in coords and b in coords:
                    count += 1

    return count


if __name__ == "__main__":
    parser = CoordsParser()

    with open(
        Path(__file__).parent / "inputs/day03.txt", "r", encoding="utf-8"
    ) as file:
        for line in file:
            parser.feed_line(line)

    coords = parser.coords

    # part 1
    # print: 283
    print(count_squares(coords))

    # part 2
    # print: 947
    print(count_squares(coords) + count_rotated_squares(coords))
