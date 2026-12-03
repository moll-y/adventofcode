import math
from pathlib import Path


def top_k_frequent(counts, k=3):
    top_k = [(0, 0)] * k
    for num, count in enumerate(counts):
        for i, (top_num, top_count) in enumerate(top_k):
            if count > top_count:
                for j in range(k - 1, i, -1):
                    top_k[j] = top_k[j - 1]
                top_k[i] = (num, count)
                break

    return [top[0] for top in top_k]


def bot_k_frequent(counts, k=3):
    bot_k = [(0, math.inf)] * k
    for num, count in enumerate(counts):
        if count == 0:
            continue
        for i, (bot_num, bot_count) in enumerate(bot_k):
            if count < bot_count:
                for j in range(k - 1, i, -1):
                    bot_k[j] = bot_k[j - 1]
                bot_k[i] = (num, count)
                break

    return [bot[0] for bot in bot_k]


if __name__ == "__main__":
    counts = [0] * 1000

    with open(
        Path(__file__).parent / "inputs/day01.txt", "r", encoding="utf-8"
    ) as file:
        for line in file:
            counts[int(line.strip())] += 1

    # part 1
    # print: 59343240
    print(math.prod(top_k_frequent(counts)))

    # part 2
    # print: 305154080
    print(math.prod(bot_k_frequent(counts)))
