"""Checks Task 2 and Task 3 on random graphs. Run: python test_graphs.py"""
import contextlib
import importlib.util
import io
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
INF = float("inf")


def load(folder):
    path = os.path.join(HERE, folder, "main.py")
    spec = importlib.util.spec_from_file_location(folder, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def printed(func, *args):
    """Run a function and return what it printed."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        func(*args)
    return out.getvalue()


task2 = load("Task2_DFS_BFS")
task3 = load("Task3_City_Navigation")
random.seed(1)

for _ in range(1500):
    n = random.randint(1, 9)
    adj = [[] for _ in range(n)]
    cities = {str(i): [] for i in range(n)}
    dist = [[0 if i == j else INF for j in range(n)] for i in range(n)]

    for _ in range(random.randint(0, 14)):
        u, v, w = random.randrange(n), random.randrange(n), random.randint(0, 20)
        adj[u].append(v)
        if u != v:
            adj[v].append(u)
        task3.add_road(cities, str(u), str(v), w)
        dist[u][v] = dist[v][u] = min(dist[u][v], w)

    # Floyd-Warshall gives the correct distances to compare with
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    # vertices in the same component can reach the same set of vertices
    groups = {tuple(d < INF for d in row) for row in dist}
    assert task2.count_components(adj) == len(groups)

    start, end = random.randrange(n), random.randrange(n)
    recursive = printed(task2.dfs_recursive, adj, start).split(":")[1].split()
    stack = printed(task2.dfs_stack, adj, start).split(":")[1].split()
    assert recursive == stack

    text = printed(task3.print_shortest_route, cities, str(start), str(end))
    if dist[start][end] == INF:
        assert "No route" in text
    else:
        assert f"(total distance = {dist[start][end]})" in text

print("All tests passed.")
