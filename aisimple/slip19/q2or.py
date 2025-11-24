import heapq

def a_star(graph, start, goal, heuristic):
    """
    graph: dict {node: {neighbor: cost}}
    heuristic: dict {node: estimated cost to goal}
    """
    # Priority queue: (f = g + h, node)
    pq = [(heuristic[start], start)]
    
    # g cost from start
    g = {start: 0}
    
    # For path reconstruction
    parent = {start: None}
    
    visited = set()

    while pq:
        f, node = heapq.heappop(pq)

        if node == goal:
            break
        
        if node in visited:
            continue
        visited.add(node)

        for neighbor, cost in graph[node].items():
            new_g = g[node] + cost
            
            if neighbor not in g or new_g < g[neighbor]:
                g[neighbor] = new_g
                f = new_g + heuristic[neighbor]
                parent[neighbor] = node
                heapq.heappush(pq, (f, neighbor))

    # Reconstruct path
    if goal not in parent:
        return None, float("inf")

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    return path, g[goal]


# -------- Example Graph ---------
graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'C': 2, 'D': 5},
    'C': {'E': 3},
    'D': {'F': 11},
    'E': {'D': 4, 'F': 2},
    'F': {'G': 1},
    'G': {}
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 3,
    'E': 2,
    'F': 1,
    'G': 0
}

path, cost = a_star(graph, 'A', 'G', heuristic)
print("Shortest Path:", path)
print("Cost:", cost)
