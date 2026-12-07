def button(label):
    label = label.strip("[]")
    if label == "bksp":
        return lambda n: n // 10
    if label == "oct":
        return lambda n: int(format(n, "o"))
    if "->" in label:
        old, new = label.split("->")
        return lambda n: int(str(n).replace(old, new))
    if label.startswith("*"):
        factor = int(label[1:])
        return lambda n: n * factor
    if label.startswith("/"):
        divisor = int(label[1:])
        return lambda n: n // divisor
    suffix, scale = int(label), 10 ** len(label)
    return lambda n: n * scale + suffix


def reachable(data, *, press_limit=None, display_limit=None):
    buttons = [button(label) for label in data.split()]
    seen = {0}
    frontier = {0}
    presses = 0
    while frontier and (press_limit is None or presses < press_limit):
        candidates = {press(n) for n in frontier for press in buttons}
        if display_limit is not None:
            candidates = {n for n in candidates if n <= display_limit}
        frontier = candidates - seen
        seen.update(frontier)
        presses += 1
    return seen


def part1(data):
    return sum(reachable(data, press_limit=3))


def part2(data):
    return sum(reachable(data, display_limit=9999))
