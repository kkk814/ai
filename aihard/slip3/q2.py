class DSU:
    """
    Disjoint Set Union (Union-Find) data structure with path compression and union by rank.
    """
    def __init__(self, num_vertices):
        self.parent = [i for i in range(num_vertices)]
        self.rank = [0] * num_vertices

    def find(self, i):
        """Finds the root parent of the set containing element i with path compression."""
        if self.parent[i] == i:
            return i
        # Path compression for efficiency
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, x, y):
        """Merges the two sets containing x and y using union by rank."""
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x != root_y:
            # Attach smaller rank tree under root of high rank tree
            if self.rank[root_x] < self.rank[root_y]:
                self.parent[root_x] = root_y
            elif self.rank[root_x] > self.rank[root_y]:
                self.parent[root_y] = root_x
            else:
                # If ranks are same, make one as root and increment its rank
                self.parent[root_y] = root_x
                self.rank[root_x] += 1
            return True
        return False

def kruskal_mst(edge_list, num_vertices):
    """
    Finds the Minimum Spanning Tree using Kruskal's algorithm.
    
    :param graph: A list of edges, where each edge is a tuple (weight, u, v).
    :param num_vertices: The total number of vertices in the graph.
    :return: A list of edges in the MST and its total cost.
    """
    mst = []  # This will store the resulting MST
    total_cost = 0
    i = 0  # An index variable, for sorted edges
    e = 0  # An index variable, for the MST

    # Step 1: Sort all the edges in non-decreasing order of their weight.
    sorted_edges = sorted(edge_list)

    # Initialize the DSU structure
    dsu = DSU(num_vertices)

    # The MST will have V-1 edges
    while e < num_vertices - 1 and i < len(sorted_edges):
        # Step 2: Pick the smallest edge
        weight, u, v = sorted_edges[i]
        i += 1

        # Step 3: Check if including this edge creates a cycle
        # If union is successful (i.e., they were in different sets), it's not a cycle.
        if dsu.union(u, v):
            e += 1
            mst.append((u, v, weight))
            total_cost += weight
            
    return mst, total_cost

# --- Main Program ---
def main():
    """Main function to define the graph and run the algorithm."""
    # 1. Define the number of vertices and the graph
    # The graph is a list of tuples: (weight, vertex1, vertex2)
    num_vertices = 4
    # Vertices are numbered 0, 1, 2, 3
    graph_edges = [
        (10, 0, 1),
        (6, 0, 2),
        (5, 0, 3),
        (15, 1, 3),
        (4, 2, 3)
    ]

    # 2. Run Kruskal's algorithm
    minimum_spanning_tree, cost = kruskal_mst(graph_edges, num_vertices)

    # 3. Print the result
    print("Edges in the Minimum Spanning Tree:")
    for u, v, weight in minimum_spanning_tree:
        print(f"Edge: {u}-{v}  Weight: {weight}")

    print(f"\nTotal cost of the Minimum Spanning Tree: {cost}")

if __name__ == "__main__":
    main()