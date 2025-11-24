import heapq

def a_star(graph, start, goal, h):
    """
    graph: dict(node -> dict(neighbor -> cost))
    start, goal: nodes
    h: heuristic dict mapping node -> estimated cost to goal
    Returns: (path_list, total_cost) or (None, inf) if no path
    """
    # g-score: best known cost from start to node
    g = {node: float('inf') for node in graph}
    g[start] = 0

    # came_from for path reconstruction
    came_from = {}

    # priority queue of (f_score, node)
    pq = [(h.get(start, 0), start)]
    visited = set()

    while pq:
        f_current, current = heapq.heappop(pq)

        # If we've reached the goal, reconstruct path
        if current == goal:
            path = []
            node = goal
            while node in came_from:
                path.append(node)
                node = came_from[node]
            path.append(start)
            path.reverse()
            return path, g[goal]

        # Skip if we've already expanded this node with a better g
        if current in visited:
            continue
        visited.add(current)

        # Explore neighbors
        for neighbor, cost in graph[current].items():
            tentative_g = g[current] + cost
            if tentative_g < g.get(neighbor, float('inf')):
                g[neighbor] = tentative_g
                came_from[neighbor] = current
                f_score = tentative_g + h.get(neighbor, 0)
                heapq.heappush(pq, (f_score, neighbor))

    return None, float('inf')


# -------------------------
# Example graph and heuristic

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'C': 2, 'D': 5},
    'C': {'D': 1},
    'D': {}
}

# Heuristic estimates to goal 'D' (must be admissible)
h = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 0
}

path, cost = a_star(graph, 'A', 'D', h)
print("Path:", path)
print("Total cost:", cost)
