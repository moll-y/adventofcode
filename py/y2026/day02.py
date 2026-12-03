from pathlib import Path


def distance(waypoints: str) -> int:
    map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    wrp = 0
    pre = 0
    for p in waypoints:
        if map[p] - pre <= 0:
            wrp += 1
        pre = map[p]

    return map[waypoints[-1]] + (wrp * 6)


if __name__ == "__main__":
    with open(
        Path(__file__).parent / "inputs/day02.txt", "r", encoding="utf-8"
    ) as file:
        # part 1
        # print: 3411
        print(distance(file.readline().strip()))
