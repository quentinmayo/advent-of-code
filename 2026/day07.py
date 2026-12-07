from fractions import Fraction


def equations(data):
    """Yield coefficients and the (x, y) right-hand side for each clue."""
    for line in data.splitlines():
        name, rule = line.split(" is ")
        words = rule.split()
        if words[0] == "at":
            terms = [(name, 1)]
            rhs = words[1].split(",")
        elif words[0] == "between":
            terms = [(name, 2), (words[1], -1), (words[3], -1)]
            rhs = (0, 0)
        else:
            terms = [(name, 1), (words[2], -1)]
            rhs = words[0].split(",")
        row = {}
        for point, coefficient in terms:
            row[point] = row.get(point, 0) + coefficient
        yield {p: v for p, v in row.items() if v}, tuple(map(Fraction, rhs))


def coordinates(data, target):
    # Each saved equation has a different leading variable with coefficient 1.
    pivots = {}
    for row, (x, y) in equations(data):
        while row:
            # Saving target for last isolates it once all other terms cancel.
            pivot = min(row, key=lambda name: (name == target, name))
            factor = row.pop(pivot)
            if pivot == target:
                return f"{x / factor},{y / factor}"
            if pivot not in pivots:
                rest = {p: Fraction(v, factor) for p, v in row.items()}
                pivots[pivot] = (rest, x / factor, y / factor)
                break
            rest, px, py = pivots[pivot]
            x -= factor * px
            y -= factor * py
            for name, coefficient in rest.items():
                row[name] = row.get(name, 0) - factor * coefficient
                if not row[name]:
                    del row[name]
    raise ValueError(f"Clues did not determine {target}")


def part1(data):
    return coordinates(data, "SHOVEL")


def part2(data):
    return coordinates(data, "X")
