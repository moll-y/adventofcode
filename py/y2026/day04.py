from pathlib import Path


def shortest_sequence(barcode: list[str]) -> int:
    for i in range(1, len(barcode) + 1):
        sequence = barcode[:i]
        for j in range(len(sequence), len(barcode), len(sequence)):
            if not comp(sequence, barcode[j : j + len(sequence)]):
                break
        else:
            return len(sequence)

    # This line is never reached.
    return len(barcode)


def comp(sequence: list[str], chunk: list[str]) -> bool:
    for i, (a, b) in enumerate(zip(sequence, chunk)):
        if a == "?":
            sequence[i] = b
        elif b != "?" and b != a:
            return False

    return True


if __name__ == "__main__":
    lines: list[list[str]] = []

    with open(
        Path(__file__).parent / "inputs/day04.txt", "r", encoding="utf-8"
    ) as file:
        for line in file:
            lines.append(list(line.rstrip("\n")))

    # part 1
    # print: 8039
    print(sum(map(shortest_sequence, lines)))

    # part 2
    # print: 1765
    print(shortest_sequence([c for line in lines for c in line]))
