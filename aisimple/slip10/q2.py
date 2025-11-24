import heapq

def a_star(graph, start, goal, h):
    """
    graph: dict(node -> dict(neighbor -> cost))
    start, goal: nodes (hashable)
    h: heuristic function or dict mapping node -> estimated cost to goal
       (if h is callable, call h(node); otherwise use h[node])
    Returns: (path_list, total_cost) or (None, float('inf')) if no path
    """
    def heuristic(n):
        return h(n) if callable(h) else h.get(n, 0)

    open_heap = []                       # priority queue of (f, counter, node)
    counter = 0
    g = {start: 0}                       # best known cost to node
    came_from = {}                       # for path reconstruction

    heapq.heappush(open_heap, (heuristic(start), counter, start))
    closed = set()

    while open_heap:
        f, _, current = heapq.heappop(open_heap)

        if current == goal:
            # reconstruct path
            path = []
            n = goal
            while n in came_from:
                path.append(n)
                n = came_from[n]
            path.append(start)
            path.reverse()
            return path, g[goal]

        if current in closed:
            continue
        closed.add(current)

        for neigh, cost in graph.get(current, {}).items():
            tentative_g = g[current] + cost
            if tentative_g < g.get(neigh, float('inf')):
                g[neigh] = tentative_g
                came_from[neigh] = current
                counter += 1
                heapq.heappush(open_heap, (tentative_g + heuristic(neigh), counter, neigh))

    return None, float('inf')


# -------------------------
# Example: small weighted graph with heuristic to goal 'G'
if __name__ == "__main__":
    graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'C': 2, 'D': 5},
        'C': {'D': 1, 'E': 3},
        'D': {'F': 11},
        'E': {'D': 4, 'F': 2},
        'F': {'G': 1},
        'G': {}
    }

    # admissible heuristic estimates to 'G' (must not overestimate)
    h = {'A': 7, 'B': 6, 'C': 4, 'D': 3, 'E': 2, 'F': 1, 'G': 0}

    path, cost = a_star(graph, 'A', 'G', h)
    print("Path:", path)
    print("Cost:", cost)
