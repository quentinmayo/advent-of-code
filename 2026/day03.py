def part1(data):
    rows = [{x for x, char in enumerate(line) if char == "#"}
            for line in data.splitlines()]
    total = 0
    for top, row in enumerate(rows):
        for bottom in range(top + 1, len(rows)):
            side = bottom - top
            shared = row & rows[bottom]
            total += sum(x + side in shared for x in shared)
    return total


def part2(data):
    points = [(x, y) for y, row in enumerate(data.splitlines())
              for x, char in enumerate(row) if char == "#"]
    trees = set(points)
    count = 0
    for index, (x, y) in enumerate(points):
        # Row-major order guarantees dy >= 0, including horizontal edges.
        for j in range(index + 1, len(points)):
            end_x, end_y = points[j]
            dx, dy = end_x - x, end_y - y
            if dx > 0 and (x - dy, y + dx) in trees and (end_x - dy, end_y + dx) in trees:
                count += 1
    return count
