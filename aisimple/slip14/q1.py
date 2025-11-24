def prim_mst(adj_matrix):
    """
    adj_matrix: n x n matrix where adj_matrix[i][j] = weight or 0/None for no edge.
    Returns: list of MST edges (u, v, weight) and total_weight
    """
    n = len(adj_matrix)
    selected = [False] * n          # vertices included in MST
    key = [float('inf')] * n       # minimal edge weight to connect vertex to MST
    parent = [-1] * n              # parent[v] is vertex that connects v to MST

    # start from vertex 0
    key[0] = 0

    for _ in range(n):
        # pick the vertex u not in MST with smallest key[u]
        u = -1
        min_key = float('inf')
        for v in range(n):
            if not selected[v] and key[v] < min_key:
                min_key = key[v]
                u = v

        if u == -1:
            break  # graph may be disconnected

        selected[u] = True

        # update keys of neighbors
        for v in range(n):
            w = adj_matrix[u][v]
            if w is not None and w != 0 and not selected[v] and w < key[v]:
                key[v] = w
                parent[v] = u

    # collect MST edges
    mst_edges = []
    total_weight = 0
    for v in range(1, n):
        if parent[v] != -1:
            mst_edges.append((parent[v], v, adj_matrix[parent[v]][v]))
            total_weight += adj_matrix[parent[v]][v]

    return mst_edges, total_weight


# -------------------------
# Example usage
if __name__ == "__main__":
    # Example graph (5 vertices: 0..4)
    # Use None or 0 to indicate no direct edge (0 here means no self-edge; use None to be explicit)
    INF = None
    adj = [
        [0,    2,    INF, 6,    INF],
        [2,    0,    3,   8,    5  ],
        [INF,  3,    0,   INF,  7  ],
        [6,    8,    INF, 0,    9  ],
        [INF,  5,    7,   9,    0  ]
    ]

    mst, total = prim_mst(adj)
    print("MST edges (u, v, weight):")
    for u, v, w in mst:
        print(f"{u} - {v} : {w}")
    print("Total weight:", total)
