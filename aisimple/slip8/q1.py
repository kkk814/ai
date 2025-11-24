import heapq

def best_first_search(graph, heuristics, start, goal):
    # Priority queue stores (heuristic_value, node)
    pq = [(heuristics[start], start)]
    visited = set()

    while pq:
        h, node = heapq.heappop(pq)
        print(node, end=" ")

        if node == goal:
            return True

        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                heapq.heappush(pq, (heuristics[neighbor], neighbor))

    return False


# Example graph (adjacency list)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# Example heuristic values
heuristics = {
    'A': 6,
    'B': 4,
    'C': 5,
    'D': 2,
    'E': 3,
    'F': 1
}

# Run Best-First Search
best_first_search(graph, heuristics, 'A', 'F')
