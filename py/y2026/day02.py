from pathlib import Path


def distance(waypoints: str) -> int:
    dis = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    lap = 0
    pre = 0
    for p in waypoints:
        if dis[p] - pre <= 0:
            lap += 1
        pre = dis[p]

    return dis[waypoints[-1]] + (lap * 6)


def rearrange(waypoints: str) -> str:
    rank = {"r": 0, "o": 5, "y": 4, "g": 3, "b": 2, "v": 1}
    return "".join(sorted(waypoints, key=rank.get))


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
