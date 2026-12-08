# --- Day 6: Obscured Airfield ---

from collections import deque
from itertools import product
from math import isqrt


def parse_connections(lines):
    graph = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        light, neighbors = line.split("-")
        graph.setdefault(light, set())
        for neighbor in neighbors.split(",") if neighbors else []:
            graph[light].add(neighbor)
            graph.setdefault(neighbor, set()).add(light)
    return graph


def distances(graph, start):
    result = {start: 0}
    pending = deque([start])
    while pending:
        light = pending.popleft()
        for neighbor in graph[light]:
            if neighbor not in result:
                result[neighbor] = result[light] + 1
                pending.append(neighbor)
    return result


def grid_coordinates(graph):
    side = isqrt(len(graph))
    if side == 0 or side * side != len(graph):
        raise ValueError("Expected a square grid")
    if side == 1:
        return {next(iter(graph)): (0, 0)}

    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    if len(corners) != 4:
        raise ValueError("Expected four grid corners")

    first_distances = distances(graph, corners[0])
    adjacent_corners = []
    for corner in corners:
        if first_distances.get(corner) == side - 1:
            adjacent_corners.append(corner)
    if not adjacent_corners or len(first_distances) != len(graph):
        raise ValueError("Expected a connected square grid")
    second_distances = distances(graph, adjacent_corners[0])

    coordinates = {}
    for light in graph:
        x = (first_distances[light] - second_distances[light] + side - 1) // 2
        y = (first_distances[light] + second_distances[light] - side + 1) // 2
        coordinates[light] = (x, y)
    return coordinates


def middle_light(graph):
    side = isqrt(len(graph))
    if side * side != len(graph) or side % 2 == 0:
        raise ValueError("Expected a square grid with an odd side length")
    coordinates = grid_coordinates(graph)
    centers = []
    for light, position in coordinates.items():
        if position == (side // 2, side // 2):
            centers.append(light)
    if len(centers) != 1:
        raise ValueError("Expected exactly one middle light")
    return centers[0]


def read_graph():
    with open('../inputs/day-06.txt') as f:
        lines = f.read().splitlines()
    return parse_connections(lines)


def part1():
    return middle_light(read_graph())


def oriented_coordinates(graph, anchors, target):
    side = isqrt(len(graph))
    if side < 2 or side * side != len(graph):
        raise ValueError("Expected a square grid with side length at least two")
    if target not in graph or not anchors or any(light not in graph for light in anchors):
        raise ValueError("Target and anchor lights must be present in the grid")

    positions = grid_coordinates(graph)
    first = next(iter(anchors))
    results = set()
    for swap, x_sign, y_sign in product((False, True), (-1, 1), (-1, 1)):
        transformed = {}
        for light in (*anchors, target):
            x, y = positions[light]
            if swap:
                x, y = y, x
            transformed[light] = (x_sign * x, y_sign * y)

        x, y = transformed[first]
        dx, dy = anchors[first][0] - x, anchors[first][1] - y
        matches = True
        for light, position in anchors.items():
            x, y = transformed[light]
            if (x + dx, y + dy) != position:
                matches = False
                break
        if matches:
            x, y = transformed[target]
            results.add((x + dx, y + dy))

    if len(results) != 1:
        raise ValueError("Anchor coordinates do not determine a unique target position")
    return results.pop()


def part2():
    anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    x, y = oriented_coordinates(read_graph(), anchors, "2026")
    return f"{x},{y}"


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())

