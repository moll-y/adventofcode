from pathlib import Path


def distance(waypoints: str) -> int:
    wei = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    wrp = 0
    pre = 0
    for p in waypoints:
        if wei[p] - pre <= 0:
            wrp += 1
        pre = wei[p]

    return wei[waypoints[-1]] + (wrp * 6)


def rearrange(waypoints: str) -> str:
    wei = {"r": 0, "o": 5, "y": 4, "g": 3, "b": 2, "v": 1}
    return "".join(sorted(waypoints, key=wei.get))


if __name__ == "__main__":
    with open(
        Path(__file__).parent / "inputs/day02.txt", "r", encoding="utf-8"
    ) as file:
        line = file.readline().strip()

    # part 1
    # print: 3411
    print(distance(line))

    # part 2
    # print: 5623
    print(distance(rearrange(line)))
