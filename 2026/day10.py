from collections import deque
from heapq import heappop, heappush
from math import prod

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def robot_rooms(region):
    """Number the open cells in each robot's isolated room, starting at the shelter."""
    board = {(r, c): tile for r, line in enumerate(region.splitlines())
             for c, tile in enumerate(line) if tile != "#"}
    rooms = []
    for shelter in (pos for pos, tile in board.items() if tile == "S"):
        queue = deque([shelter])
        cells = [shelter]
        index = {shelter: 0}
        distances = [0]
        while queue:
            r, c = queue.popleft()
            for dr, dc in DIRECTIONS:
                neighbor = (r + dr, c + dc)
                if neighbor in board and neighbor not in index:
                    index[neighbor] = len(cells)
                    distances.append(distances[index[r, c]] + 1)
                    cells.append(neighbor)
                    queue.append(neighbor)
        start, = (index[pos] for pos in cells if board[pos] == "@")
        moves = [tuple(index.get((r + dr, c + dc), i) for dr, dc in DIRECTIONS)
                 for i, (r, c) in enumerate(cells)]
        rooms.append((start, distances, moves))
    return rooms


def broadcast_steps(rooms):
    starts, distances, moves = zip(*rooms)
    goal = (0,) * len(rooms)

    def estimate(state):
        return max(table[pos] for table, pos in zip(distances, state))

    queue = [(estimate(starts), 0, starts)]
    best = {starts: 0}
    while queue:
        _, negative_steps, state = heappop(queue)
        steps = -negative_steps
        if state == goal:
            return steps
        if best[state] != steps:
            continue
        for direction in range(4):
            after = tuple(table[pos][direction] for table, pos in zip(moves, state))
            cost = steps + 1
            if cost < best.get(after, float("inf")):
                best[after] = cost
                heappush(queue, (cost + estimate(after), -cost, after))
    raise ValueError("The robots cannot reach all shelters together")


def part1(data):
    return prod(sum(distances[start] for start, distances, _ in robot_rooms(region))
                for region in data.strip().split("\n\n"))


def part2(data):
    return prod(broadcast_steps(robot_rooms(region)) for region in data.strip().split("\n\n"))
