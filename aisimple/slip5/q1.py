import heapq

def dijkstra(graph, start, goal):
    # distance dictionary
    dist = {node: float('inf') for node in graph}
    dist[start] = 0

    # to reconstruct path
    parent = {start: None}

    # priority queue: (distance, node)
    pq = [(0, start)]

    while pq:
        current_dist, node = heapq.heappop(pq)

        # stop early if we reach the goal
        if node == goal:
            break

        # skip if a better path already exists
        if current_dist > dist[node]:
            continue

        # check neighbors
        for neighbor, weight in graph[node].items():
            new_dist = current_dist + weight

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                parent[neighbor] = node
                heapq.heappush(pq, (new_dist, neighbor))

    # reconstruct shortest path
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    path.reverse()

    return dist[goal], path


# -----------------------------
# Example Weighted Graph (Adjacency List)

graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'C': 5, 'D': 10},
    'C': {'E': 3},
    'D': {'F': 11},
    'E': {'D': 4},
    'F': {}
}

distance, path = dijkstra(graph, 'A', 'F')

print("Shortest distance:", distance)
print("Shortest path:", path)
