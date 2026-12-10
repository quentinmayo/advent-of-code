from math import isqrt


def parameters(data):
    fields = dict(line.split(": ", 1) for line in data.splitlines())
    return fields["Seed"], int(fields["Password start"]), int(fields["Password length"])


def letter_at(seed, index):
    while index >= len(seed):
        offset = index - len(seed)
        completed = (isqrt(8 * offset + 1) - 1) // 2
        offset_in_block = offset - completed * (completed + 1) // 2
        # Step completed + 1 copies backward from zero-based index 2 * completed.
        index = 2 * completed - offset_in_block
    return seed[index]


def password(seed, start, length):
    return "".join(letter_at(seed, i) for i in range(start - 1, start - 1 + length))


def part1(data):
    return password(*parameters(data))


def part2(data):
    seed, start, length = parameters(data)
    return password(seed, start + 100_000_000_000_000, length)
