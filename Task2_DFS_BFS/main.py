import os
from collections import deque


def load_graph(filename="graph.txt"):
    """Read vertices and edges from a text file and build an adjacency list."""
    path = filename
    # Look next to the script if not found in the current working directory
    if not os.path.exists(path):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)

    with open(path, "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    if not lines:
        return []

    v_count, e_count = map(int, lines[0].split())
    adj = [[] for _ in range(v_count)]

    # Add each edge in both directions (undirected graph)
    for line in lines[1:1 + e_count]:
        try:
            u, v = map(int, line.split())
        except ValueError:
            print("Skipped wrong line:", line)
            continue
        if not (0 <= u < v_count and 0 <= v < v_count):
            print("Skipped edge with unknown vertex:", line)
            continue
        adj[u].append(v)
        if u != v:
            adj[v].append(u)
    return adj


def print_adj_list(adj):
    """Print the adjacency list representation of the graph."""
    print("\nAdjacency List:")
    for i, neighbors in enumerate(adj):
        items = [str(n) for n in neighbors] + ["None"]
        print(f"{i} -> {' -> '.join(items)}")


def dfs_recursive(adj, start):
    """Perform recursive DFS starting from the given vertex and print order."""
    visited = [False] * len(adj)
    order = []

    def helper(v):
        visited[v] = True
        order.append(str(v))
        for nxt in adj[v]:
            if not visited[nxt]:
                helper(nxt)

    helper(start)
    print("DFS (Recursive):", " ".join(order))


def dfs_stack(adj, start):
    """Perform iterative DFS using a stack and print visited order."""
    visited = [False] * len(adj)
    stack = [start]
    order = []

    while stack:
        v = stack.pop()
        if visited[v]:
            continue
        visited[v] = True  # mark when popped, not when pushed
        order.append(str(v))
        # push in reverse so the first neighbor is visited first
        for nxt in reversed(adj[v]):
            if not visited[nxt]:
                stack.append(nxt)

    print("DFS (Stack):    ", " ".join(order))


def bfs_queue(adj, start):
    """Perform Breadth-First Search (BFS) using a queue and print visited order."""
    visited = [False] * len(adj)
    queue = deque([start])
    visited[start] = True
    order = []

    while queue:
        v = queue.popleft()
        order.append(str(v))
        for nxt in adj[v]:
            if not visited[nxt]:
                visited[nxt] = True
                queue.append(nxt)

    print("BFS (Queue):    ", " ".join(order))


def count_components(adj):
    """Count the number of connected components in the graph using DFS."""
    visited = [False] * len(adj)
    count = 0

    for i in range(len(adj)):
        if not visited[i]:
            stack = [i]
            visited[i] = True
            while stack:
                v = stack.pop()
                for nxt in adj[v]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append(nxt)
            count += 1
    return count


def main():
    try:
        adj = load_graph("graph.txt")
    except OSError:
        print("Could not open graph.txt.")
        return
    except ValueError:
        print("First line of graph.txt must be: vertices edges")
        return

    if not adj:
        print("Graph is empty.")
        return

    print_adj_list(adj)
    print(f"\nConnected components: {count_components(adj)}")

    # Repeatedly run DFS and BFS from any start vertex chosen by the user
    try:
        while True:
            try:
                start = int(input(f"\nEnter start vertex (0-{len(adj) - 1}, or -1 to exit): "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if start == -1:
                break
            if not (0 <= start < len(adj)):
                print("Invalid start vertex.")
                continue

            dfs_recursive(adj, start)
            dfs_stack(adj, start)
            bfs_queue(adj, start)
    except EOFError:
        pass


if __name__ == "__main__":
    main()
