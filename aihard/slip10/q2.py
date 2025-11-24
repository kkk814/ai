import heapq

def a_star_algorithm(graph, start_node, goal_node, heuristic):
    """
    Implements the A* search algorithm to find the shortest path.
    
    :param graph: A dictionary representing the graph (adjacency list with weights).
    :param start_node: The starting node.
    :param goal_node: The target node.
    :param heuristic: A dictionary with heuristic estimates from each node to the goal.
    :return: The shortest path as a list of nodes, or None if no path is found.
    """
    
    # Priority queue to store nodes to visit: (f_score, node)
    open_set = [(0, start_node)]
    
    # Dictionary to reconstruct the path: came_from[n] is the node immediately preceding n on the cheapest path
    came_from = {}
    
    # g_score[n] is the cost of the cheapest path from start to n currently known
    g_score = {node: float('inf') for node in graph}
    g_score[start_node] = 0
    
    # f_score[n] = g_score[n] + h(n)
    f_score = {node: float('inf') for node in graph}
    f_score[start_node] = heuristic[start_node]

    while open_set:
        # Get the node in open_set having the lowest f_score value
        _, current_node = heapq.heappop(open_set)
        
        # Optimization: If we have already found a better path to the current_node,
        # skip processing this one. This is crucial because we might have added
        # the same node to the open_set multiple times with different f_scores.
        if f_score[current_node] < _: # `_` holds the f_score from the heap
            continue

        # --- If we reached the goal, reconstruct and return the path ---
        if current_node == goal_node:
            path = []
            while current_node in came_from:
                path.append(current_node)
                current_node = came_from[current_node]
            path.append(start_node)
            return path[::-1] # Return reversed path

        # --- Explore neighbors of the current node ---
        for neighbor, weight in graph[current_node].items():
            # tentative_g_score is the distance from start to the neighbor through current
            tentative_g_score = g_score[current_node] + weight
            
            # If this path to the neighbor is better than any previously recorded one
            if tentative_g_score < g_score[neighbor]:
                # This path is better. Record it.
                came_from[neighbor] = current_node
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = g_score[neighbor] + heuristic[neighbor]
                
                # Add the neighbor to the open set. It's okay to have duplicates,
                # as we'll only process the one with the lowest f_score.
                heapq.heappush(open_set, (f_score[neighbor], neighbor))
                    
    # If the loop completes and we haven't found the goal, no path exists
    return None

# --- Main Program ---

# 1. Define the graph with nodes and weighted edges
graph_g = {
    'A': {'B': 1, 'C': 4, 'D': 3},
    'B': {'A': 1, 'D': 5},
    'C': {'A': 4, 'G': 5},
    'D': {'A': 3, 'B': 5, 'G': 2},
    'G': {'C': 5, 'D': 2}
}

# 2. Define the heuristic values (estimated distance from each node to the goal 'G')
#    This must be admissible (never overestimates the true cost).
heuristic_h = {
    'A': 7,
    'B': 6,
    'C': 3,
    'D': 2,
    'G': 0
}

# 3. Set the start and goal nodes
start = 'A'
goal = 'G'

# 4. Run the A* algorithm
path = a_star_algorithm(graph_g, start, goal, heuristic_h)

# 5. Print the result
if path:
    print(f"Shortest path found from '{start}' to '{goal}':")
    print(" -> ".join(path))
    
    # Calculate and print the total cost
    total_cost = 0
    for i in range(len(path) - 1):
        total_cost += graph_g[path[i]][path[i+1]]
    print(f"Total cost: {total_cost}")
else:
    print(f"No path found from '{start}' to '{goal}'.")