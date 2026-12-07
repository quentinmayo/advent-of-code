def minimum_length(barcode):
    for size in range(1, len(barcode) + 1):
        pattern = ["?"] * size
        for i, color in enumerate(barcode):
            if color == "?":
                continue
            slot = i % size
            if pattern[slot] not in ("?", color):
                break
            pattern[slot] = color
        else:
            return size


def part1(data):
    return sum(minimum_length(line) for line in data.splitlines())


def part2(data):
    return minimum_length("".join(data.split()))
