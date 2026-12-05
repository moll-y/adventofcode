def shortest_sequence(barcode: str) -> int:
    """
    First attempt.
    """

    seen: set[str] = set()
    ins = ""

    # Find the largest unique sequence.
    # red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
    # [rgbrgbrgbr]
    # [rgb]rgbrgbr
    # Note: this will only pass test 1.
    for c in barcode:
        if c in seen:
            break
        seen.add(c)
        ins += c

    count = 0
    for i in range(len(ins), len(barcode), len(ins)):
        end = min(len(barcode) - i, len(ins))
        if barcode[i : i + end] == ins[:end]:
            count += 1

    return count
