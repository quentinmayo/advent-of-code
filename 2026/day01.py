from collections import Counter
from math import prod


def ranked_ids(data):
    counts = Counter(map(int, data.split()))
    return sorted(counts, key=counts.get)


def part1(data):
    return prod(ranked_ids(data)[-3:])


def part2(data):
    return prod(ranked_ids(data)[:3])
