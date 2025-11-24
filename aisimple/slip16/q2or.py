# Kruskal's algorithm with simple union-find (path compression + union by rank)

def kruskal(edges, num_vertices):
    """
    edges: list of tuples (weight, u, v)
    num_vertices: number of vertices (assumed vertices labeled 0..num_vertices-1)
    Returns: (mst_edges, total_weight)
    """
    # --- Union-Find ---
    parent = list(range(num_vertices))
    rank = [0] * num_vertices

    def find(x):
        # path compression
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        # union by rank
        if rank[rx] < rank[ry]:
            parent[rx] = ry
        elif rank[rx] > rank[ry]:
            parent[ry] = rx
        else:
            parent[ry] = rx
            rank[rx] += 1
        return True

    # --- Kruskal ---
    mst = []
    total_weight = 0

    # sort edges by weight
    edges_sorted = sorted(edges, key=lambda e: e[0])

    for w, u, v in edges_sorted:
        if union(u, v):
            mst.append((u, v, w))
            total_weight += w
            if len(mst) == num_vertices - 1:
                break

    return mst, total_weight


# -----------------------
# Example usage:

if __name__ == "__main__":
    # Graph with 5 vertices (0..4)
    # edges: (weight, u, v)
    edges = [
        (1, 0, 1),
        (3, 0, 2),
        (3, 1, 2),
        (6, 0, 3),
        (4, 1, 3),
        (2, 1, 4),
        (5, 3, 4)
    ]
    num_vertices = 5

    mst_edges, total = kruskal(edges, num_vertices)
    print("MST edges (u, v, weight):")
    for u, v, w in mst_edges:
        print(u, v, w)
    print("Total weight:", total)
