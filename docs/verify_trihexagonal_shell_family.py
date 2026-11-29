"""Exact coordinate check of the regular-hexagon family. Run with Python 3."""
from collections import defaultdict


def radius(x, y):
    return max(abs(x), abs(y), abs(x + y))


def connected(nodes, neighbors):
    seen = {next(iter(nodes))}
    stack = list(seen)
    while stack:
        for cell in neighbors[stack.pop()].intersection(nodes).difference(seen):
            seen.add(cell)
            stack.append(cell)
    return seen == nodes


def check(r):
    # Include two exterior rings, so the entire hole and shell stars fit inside.
    limit = r + 2
    vertices = {(x, y) for x in range(-limit, limit + 1)
                for y in range(-limit, limit + 1) if radius(x, y) <= limit}
    inner = {v for v in vertices if radius(*v) < r}
    rim = {v for v in vertices if radius(*v) == r}
    hole, shell = set(inner), set(rim)
    neighbors = defaultdict(set)
    omitted = {(r, 0), (r, -1)}
    for x, y in vertices:
        for step in (-1, 1):
            # A vertex is a coordinate pair; a face is a triple of vertices.
            face = ((x, y), (x + step, y), (x, y + step))
            corners = set(face)
            if not corners <= vertices:
                continue
            for v in corners:
                neighbors[v].add(face)
                neighbors[face].add(v)
            if all(radius(*v) <= r for v in corners):
                hole.add(face)
            elif len(corners & rim) == 2 and corners & rim != omitted:
                shell.add(face)

    assert hole.isdisjoint(shell)
    assert len(hole) == 9*r*r - 3*r + 1 and len(shell) == 12*r - 1
    assert all(len(neighbors[c]) == (6 if len(c) == 2 else 3) for c in hole)
    corona = {other for c in hole for other in neighbors[c]} - hole
    assert corona == rim and corona <= shell
    assert connected(hole, neighbors) and connected(shell, neighbors)
    assert connected(set(neighbors) - hole - shell, neighbors)
    capacity = (len(shell)**2 + 6) // 18
    assert (len(hole) > capacity) == (r >= 2)
    return len(shell), len(hole), capacity


if __name__ == "__main__":
    print("radius shell hole proposed_capacity")
    for r in range(1, 25):
        print(r, *check(r))
