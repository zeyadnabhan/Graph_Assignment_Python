class Graph:
    """Graph ADT implemented using an adjacency matrix."""

    def __init__(self, directed, weighted):
        self.vertices = 0
        self.directed = bool(directed)
        self.weighted = bool(weighted)
        self.matrix = []   # Stores edge weights (or 1 if unweighted)
        self.present = []  # Stores 1 if an edge exists, 0 otherwise

    def insert_vertex(self):
        """Add a new vertex and expand the matrices by one row and column."""
        for row in self.matrix:
            row.append(0)
        for row in self.present:
            row.append(0)
        self.vertices += 1
        self.matrix.append([0] * self.vertices)
        self.present.append([0] * self.vertices)
        return self.vertices - 1

    def is_valid(self, v):
        """Check whether vertex index v is within valid bounds."""
        return 0 <= v < self.vertices

    def insert_edge(self, src, dest, weight=1):
        """Insert an edge between src and dest; returns True on success."""
        if not self.is_valid(src) or not self.is_valid(dest):
            return False

        # Unweighted edges always store weight 1
        if not self.weighted:
            weight = 1

        self.present[src][dest] = 1
        self.matrix[src][dest] = weight

        # Mirror the edge in the reverse direction for undirected graphs
        if not self.directed:
            self.present[dest][src] = 1
            self.matrix[dest][src] = weight
        return True

    def remove_edge(self, src, dest):
        """Remove an existing edge between src and dest; returns True if removed."""
        if not self.is_valid(src) or not self.is_valid(dest) or self.present[src][dest] == 0:
            return False

        self.present[src][dest] = 0
        self.matrix[src][dest] = 0

        # Remove the reverse edge as well for undirected graphs
        if not self.directed:
            self.present[dest][src] = 0
            self.matrix[dest][src] = 0
        return True

    def print_matrix(self):
        """Print the graph as a formatted adjacency matrix table."""
        if self.vertices == 0:
            print("Graph is empty.")
            return

        # Column width depends on the longest number so the table stays aligned
        longest = max(len(str(x)) for row in self.matrix for x in row)
        width = max(longest, len(str(self.vertices))) + 2

        print("\nAdjacency Matrix:")
        print("    |" + "".join(f"{j:{width}d}" for j in range(self.vertices)))
        print("----+" + "-" * (width * self.vertices))
        for i in range(self.vertices):
            row = "".join(f"{x:{width}d}" for x in self.matrix[i])
            print(f"{i:3d} |{row}")

    def print_list(self):
        """Print each vertex followed by its connected neighbors."""
        if self.vertices == 0:
            print("Graph is empty.")
            return

        print("\nAdjacency List:")
        for i in range(self.vertices):
            items = []
            for j in range(self.vertices):
                if self.present[i][j]:
                    items.append(f"{j}(w:{self.matrix[i][j]})" if self.weighted else str(j))
            items.append("None")
            print(f"{i} -> {' -> '.join(items)}")

    def print_degrees(self):
        """Compute and print a table of degrees for all vertices."""
        if self.vertices == 0:
            print("Graph is empty.")
            return

        if self.directed:
            # Directed graph: count incoming (column i) and outgoing (row i) edges
            print("\nVertex | In-Degree | Out-Degree")
            print("-------+-----------+-----------")
            for i in range(self.vertices):
                in_deg = sum(self.present[j][i] for j in range(self.vertices))
                out_deg = sum(self.present[i][j] for j in range(self.vertices))
                print(f"{i:6d} | {in_deg:9d} | {out_deg:10d}")
        else:
            # Undirected graph: count incident edges (self-loop counts as 2)
            print("\nVertex | Degree")
            print("-------+-------")
            for i in range(self.vertices):
                deg = 0
                for j in range(self.vertices):
                    if self.present[i][j]:
                        deg += 2 if i == j else 1
                print(f"{i:6d} | {deg:6d}")


def read_int(prompt):
    """Prompt the user repeatedly until a valid integer is entered."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def read_choice(prompt):
    """Read 0 or 1 only."""
    while True:
        value = read_int(prompt)
        if value in (0, 1):
            return value
        print("Please enter 0 or 1.")


def main():
    try:
        # Configure graph properties at startup
        directed = read_choice("Graph type (0 = Undirected, 1 = Directed): ")
        weighted = read_choice("Edge weight (0 = Unweighted, 1 = Weighted): ")
        g = Graph(directed, weighted)

        # Interactive menu loop
        while True:
            print("\n1. Insert vertex\n"
                  "2. Insert edge\n"
                  "3. Remove edge\n"
                  "4. Print adjacency matrix\n"
                  "5. Print adjacency list\n"
                  "6. Compute degree of each vertex\n"
                  "0. Exit")
            choice = read_int("Choice: ")

            if choice == 0:
                print("Exiting...")
                break
            elif choice == 1:
                print(f"Inserted vertex {g.insert_vertex()}.")
            elif choice in (2, 3):
                # Ensure at least one vertex exists before adding or removing edges
                if g.vertices == 0:
                    print("No vertices yet. Insert vertices first.")
                    continue
                parts = input(f"Enter src and dest (0-{g.vertices - 1}): ").split()
                if len(parts) != 2:
                    print("Please enter two numbers (example: 0 1).")
                    continue
                try:
                    src, dest = int(parts[0]), int(parts[1])
                except ValueError:
                    print("Invalid numbers.")
                    continue

                if choice == 2:
                    weight = read_int("Enter weight: ") if g.weighted else 1
                    print("Edge added." if g.insert_edge(src, dest, weight) else "Invalid vertices.")
                else:
                    print("Edge removed." if g.remove_edge(src, dest) else "Edge not found or invalid vertices.")
            elif choice == 4:
                g.print_matrix()
            elif choice == 5:
                g.print_list()
            elif choice == 6:
                g.print_degrees()
            else:
                print("Invalid choice.")
    except EOFError:
        pass


if __name__ == "__main__":
    main()
