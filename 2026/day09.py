from collections import deque

# Clockwise from north. Bits mark the directions in which a trace connects.
DIRECTIONS = ((-1, 0), (0, 1), (1, 0), (0, -1))
SHAPES = {"#": 0, "|": 5, "-": 10, "F": 6, "7": 12, "L": 3, "J": 9}
TIMES = {0: 0, 5: 2, 10: 3, 6: 5, 12: 7, 3: 11, 9: 13}
TRACES = set(TIMES) - {0}


def repair(data):
    grid = {}
    for r, line in enumerate(data.splitlines()):
        for c, tile in enumerate(line):
            grid[r, c] = TRACES.copy() if tile == "." else {SHAPES[tile]}

    propagate(grid, grid)
    return grid


def propagate(grid, changed):
    queue = deque(changed)
    while queue:
        r, c = queue.popleft()
        shapes = grid[r, c]
        for direction, (dr, dc) in enumerate(DIRECTIONS):
            other = r + dr, c + dc
            neighbor = grid.get(other, {0})
            bit = 1 << direction
            opposite = 1 << ((direction + 2) % 4)
            possible = {bool(shape & opposite) for shape in neighbor}
            allowed = {shape for shape in shapes if bool(shape & bit) in possible}
            if allowed != shapes:
                if not allowed:
                    raise ValueError("Inconsistent trace clues")
                grid[r, c] = shapes = allowed
                queue.extend((r + dy, c + dx) for dy, dx in DIRECTIONS
                             if (r + dy, c + dx) in grid)


def print_time(grid):
    return sum(TIMES[next(iter(shapes))] * (1 + r + 1000 * c)
               for (r, c), shapes in grid.items() if len(shapes) == 1)


def part1(data):
    return print_time(repair(data))


def adjacent(pos, mask):
    r, c = pos
    for d, (dr, dc) in enumerate(DIRECTIONS):
        if mask & (1 << d):
            yield (r + dr, c + dc)


def forced_paths(grid):
    # An edge shared by every remaining shape is part of the final loop.
    forced = {}
    for pos, shapes in grid.items():
        if shapes != {0}:
            mask = 15
            for shape in shapes:
                mask &= shape
            forced[pos] = list(adjacent(pos, mask))
    component = {}
    sizes = {}
    for start in forced:
        if start in component:
            continue
        stack = [start]
        component[start] = start
        size = 0
        while stack:
            pos = stack.pop()
            size += 1
            for other in forced[pos]:
                if other not in component:
                    component[other] = start
                    stack.append(other)
        sizes[start] = size
    return component, sizes


def complete_circuit(grid):
    trace_count = sum(shapes != {0} for shapes in grid.values())
    while True:
        component, sizes = forced_paths(grid)
        changed = set()
        for pos, shapes in grid.items():
            if len(shapes) == 1:
                continue
            allowed = set()
            for shape in shapes:
                a, b = adjacent(pos, shape)
                path = component[a]
                # Joining ends of the same path makes a cycle. It can only
                # be the final circuit if it includes every trace cell.
                cycle_size = sizes[path] + (component[pos] != path)
                if path != component[b] or cycle_size == trace_count:
                    allowed.add(shape)
            if not allowed:
                raise ValueError("A trace would close a premature loop")
            if shapes != allowed:
                grid[pos] = allowed
                changed.add(pos)
        if not changed:
            break
        # Each changed cell can immediately constrain its neighbors.
        propagate(grid, {other for pos in changed for other in adjacent(pos, 15) if other in grid})

    if len(sizes) != 1 or any(len(shapes) != 1 for shapes in grid.values()):
        raise ValueError("Single-loop deductions did not finish the board")
    return grid


def part2(data):
    return print_time(complete_circuit(repair(data)))
