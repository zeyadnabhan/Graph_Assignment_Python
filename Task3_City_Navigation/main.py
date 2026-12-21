import os


def add_road(graph, c1, c2, dist):
    """Add an undirected weighted road between cities c1 and c2."""
    # Dijkstra requires non-negative distances
    if dist < 0:
        return
    graph.setdefault(c1, [])
    graph.setdefault(c2, [])
    graph[c1].append((c2, dist))
    if c1 != c2:
        graph[c2].append((c1, dist))


def load_city_map(filename="cities.txt"):
    """Load city roads ('City1 City2 distance') from a file into a weighted adjacency list."""
    path = filename
    # Look next to the script if not found in the current working directory
    if not os.path.exists(path):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)

    graph = {}
    with open(path, "r") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 3:
                try:
                    add_road(graph, parts[0], parts[1], int(parts[2]))
                except ValueError:
                    continue
    return graph


def print_city_map(graph):
    """Print each city and its connected neighboring cities with distances."""
    print("\nCity Map (Adjacency List with Weights):")
    for city, roads in graph.items():
        items = [f"{dest} ({dist})" for dest, dist in roads] + ["None"]
        print(f"  {city} -> {' -> '.join(items)}")


def find_city(graph, name):
    """Find a city by name, ignoring upper/lower case."""
    for city in graph:
        if city.lower() == name.lower():
            return city
    return None


def print_shortest_route(graph, start, end):
    """Find and print the shortest path between start and end using Dijkstra's algorithm."""
    start = find_city(graph, start)
    end = find_city(graph, end)
    if start is None or end is None:
        print("One or both cities not found.")
        return

    dist = {city: float("inf") for city in graph}
    parent = {city: None for city in graph}
    visited = set()
    dist[start] = 0

    # Main Dijkstra loop: pick the unvisited city with the smallest known distance
    for _ in range(len(graph)):
        u = None
        for city in graph:
            if city not in visited and (u is None or dist[city] < dist[u]):
                u = city

        if u is None or dist[u] == float("inf"):
            break
        visited.add(u)
        if u == end:  # Stop early once the destination city is reached
            break

        # Relax all outgoing roads from city u
        for nxt, w in graph[u]:
            if nxt not in visited and dist[u] + w < dist[nxt]:
                dist[nxt] = dist[u] + w
                parent[nxt] = u

    if dist[end] == float("inf"):
        print(f"No route found between {start} and {end}.")
        return

    # Reconstruct the shortest path backwards from end to start
    path = []
    cur = end
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    print(f"Shortest route (total distance = {dist[end]}): {' -> '.join(path)}")


def main():
    try:
        graph = load_city_map("cities.txt")
    except OSError:
        print("Could not open cities.txt.")
        return

    if not graph:
        print("City map is empty.")
        return

    print_city_map(graph)

    # Let the user query shortest routes between pairs of cities
    try:
        while True:
            start = input("\nStart city (or 'exit'): ").strip()
            if start.lower() == "exit":
                break
            end = input("Destination city: ").strip()
            print_shortest_route(graph, start, end)
    except EOFError:
        pass


if __name__ == "__main__":
    main()
