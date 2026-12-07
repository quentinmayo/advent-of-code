from collections import Counter

COLORS = "roygbv"


def step(position, color):
    return (COLORS.index(color) - position) % len(COLORS) or len(COLORS)


def part1(data):
    position = 0
    for color in data.strip():
        position += step(position, color)
    return position


def part2(data):
    counts = Counter(data.strip())
    position = 0
    # The current color gives six steps. The previous color gives five.
    for color in COLORS[0] + COLORS[:0:-1]:
        if counts[color]:
            position += step(position, color) + (counts[color] - 1) * len(COLORS)
    return position
