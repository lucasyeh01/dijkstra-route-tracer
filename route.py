"""Trace a shortest path on a small directed graph."""
import argparse
from math import inf
from pathlib import Path


def shortest_path(n, edges, source, sink, trace=False):
    if not 1 <= n <= 100 or not (1 <= source <= n and 1 <= sink <= n):
        raise ValueError("Use 1 to 100 vertices and valid endpoints.")
    matrix = [[inf] * (n + 1) for _ in range(n + 1)]
    for i, j, weight in edges:
        if not (1 <= i <= n and 1 <= j <= n and weight >= 0):
            raise ValueError("Invalid edge")
        matrix[i][j] = min(weight, matrix[i][j])

    distance = [inf] * (n + 1)
    parent = [None] * (n + 1)
    distance[source] = 0
    remaining = set(range(1, n + 1))
    while remaining:
        u = min(remaining, key=lambda v: (distance[v], v))
        if distance[u] == inf:
            break
        remaining.remove(u)
        for v in remaining:
            candidate = distance[u] + matrix[u][v]
            if candidate < distance[v]:
                distance[v], parent[v] = candidate, u
        if trace:
            print(f"Settled {u} | distances {distance[1:]} | parents {parent[1:]}")
        if u == sink:
            break

    if distance[sink] == inf:
        return inf, []
    path = [sink]
    while path[-1] != source:
        path.append(parent[path[-1]])
    return distance[sink], path[::-1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("source", type=int)
    parser.add_argument("sink", type=int)
    args = parser.parse_args()
    try:
        first, *rows = args.graph.read_text(encoding="utf-8").splitlines()
        edges = (map(int, row.split()) for row in rows if row.strip())
        cost, path = shortest_path(int(first), edges, args.source, args.sink, True)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Route {path}, cost {cost}" if path else "No route")
