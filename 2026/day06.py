from collections import defaultdict, deque


def wiring(data):
    graph = defaultdict(set)
    for line in data.splitlines():
        node, neighbors = line.split("-")
        node = int(node)
        for neighbor in map(int, neighbors.split(",")):
            graph[node].add(neighbor)
            graph[neighbor].add(node)
    return graph


def distances(graph, starts):
    distance = dict.fromkeys(starts, 0)
    queue = deque(distance)
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distance:
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)
    return distance


def part1(data):
    graph = wiring(data)
    border = [node for node in graph if len(graph[node]) < 4]
    depth = distances(graph, border)
    return max(depth, key=depth.get)


def locate_light(data, anchors, target):
    graph = wiring(data)
    corners = [node for node in graph if len(graph[node]) == 2]
    origin = corners[0]
    from_origin = distances(graph, [origin])
    adjacent = min(corners[1:], key=from_origin.get)
    from_adjacent = distances(graph, [adjacent])
    span = from_origin[adjacent]

    # With the corners at (0, 0) and (span, 0), subtract their distances
    # x + y and span - x + y to recover x, then recover y.
    points = {}
    for node, distance in from_origin.items():
        x = (distance - from_adjacent[node] + span) // 2
        points[node] = (x, distance - x)

    first = next(iter(anchors))
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                def orient(node):
                    x, y = points[node]
                    return (sx * y, sy * x) if swap else (sx * x, sy * y)

                x0, y0 = orient(first)
                tx, ty = anchors[first][0] - x0, anchors[first][1] - y0

                def aligned(node):
                    x, y = orient(node)
                    return x + tx, y + ty

                if all(aligned(node) == position for node, position in anchors.items()):
                    return aligned(target)
    raise ValueError("No orientation matches the three anchors")


def part2(data):
    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    x, y = locate_light(data, anchors, 2026)
    return f"{x},{y}"
