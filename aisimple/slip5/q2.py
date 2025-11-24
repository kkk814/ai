def dfs_limited(graph, node, goal, depth):
    """Depth-limited DFS"""
    if depth == 0:
        return node == goal
    if depth > 0:
        for neighbor in graph.get(node, []):
            if dfs_limited(graph, neighbor, goal, depth - 1):
                return True
    return False


def iddfs(graph, start, goal, max_depth):
    """Iterative Deepening DFS"""
    for depth in range(max_depth + 1):
        print(f"Searching at depth limit = {depth}")
        if dfs_limited(graph, start, goal, depth):
            return True
    return False


# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': ['G'],
    'G': []
}

# Perform IDDFS
found = iddfs(graph, 'A', 'G', 5)
print("Goal found:", found)
