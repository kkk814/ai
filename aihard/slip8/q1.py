import heapq

def best_first_search(graph, start_node, goal_node, heuristic):
    """
    Implements the Best-First Search algorithm.
    
    :param graph: A dictionary representing the graph as an adjacency list with edge weights.
    :param start_node: The starting node.
    :param goal_node: The target node.
    :param heuristic: A dictionary with heuristic estimates from each node to the goal.
    :return: The path as a list of nodes, or None if no path is found.
    """
    
    # Priority queue to store nodes to visit: (heuristic_value, node)
    priority_queue = []
    heapq.heappush(priority_queue, (heuristic[start_node], start_node))
    
    # A set to keep track of visited nodes to avoid cycles
    visited = set()
    
    # A dictionary to reconstruct the path: came_from[n] is the node that led to n
    came_from = {start_node: None}
    
    while priority_queue:
        # Get the node with the lowest heuristic value from the queue
        _, current_node = heapq.heappop(priority_queue)
        
        # If we have already visited this node, skip it
        if current_node in visited:
            continue
            
        # Mark the current node as visited
        visited.add(current_node)
        
        # --- Goal Check ---
        if current_node == goal_node:
            # Reconstruct and return the path
            path = []
            while current_node is not None:
                path.insert(0, current_node)
                current_node = came_from[current_node]
            return path

        # --- Explore Neighbors ---
        for neighbor, _ in graph[current_node].items():
            if neighbor not in visited:
                # Record the path
                came_from[neighbor] = current_node
                # Push the neighbor onto the queue with its heuristic value as priority
                heapq.heappush(priority_queue, (heuristic[neighbor], neighbor))
                
    # If the loop completes and we haven't found the goal, no path exists
    return None

# --- Main Program ---
if __name__ == "__main__":
    # 1. Define the graph with cities and their distances (edge weights)
    romania_graph = {
        'Arad': {'Zerind': 75, 'Sibiu': 140, 'Timisoara': 118},
        'Zerind': {'Arad': 75, 'Oradea': 71},
        'Oradea': {'Zerind': 71, 'Sibiu': 151},
        'Sibiu': {'Arad': 140, 'Oradea': 151, 'Fagaras': 99, 'Rimnicu Vilcea': 80},
        'Timisoara': {'Arad': 118, 'Lugoj': 111},
        'Lugoj': {'Timisoara': 111, 'Mehadia': 70},
        'Mehadia': {'Lugoj': 70, 'Drobeta': 75},
        'Drobeta': {'Mehadia': 75, 'Craiova': 120},
        'Craiova': {'Drobeta': 120, 'Rimnicu Vilcea': 146, 'Pitesti': 138},
        'Rimnicu Vilcea': {'Sibiu': 80, 'Craiova': 146, 'Pitesti': 97},
        'Fagaras': {'Sibiu': 99, 'Bucharest': 211},
        'Pitesti': {'Rimnicu Vilcea': 97, 'Craiova': 138, 'Bucharest': 101},
        'Bucharest': {'Fagaras': 211, 'Pitesti': 101, 'Giurgiu': 90, 'Urziceni': 85},
        'Giurgiu': {'Bucharest': 90},
        'Urziceni': {'Bucharest': 85, 'Hirsova': 98, 'Vaslui': 142},
        'Hirsova': {'Urziceni': 98, 'Eforie': 86},
        'Eforie': {'Hirsova': 86},
        'Vaslui': {'Urziceni': 142, 'Iasi': 92},
        'Iasi': {'Vaslui': 92, 'Neamt': 87},
        'Neamt': {'Iasi': 87}
    }

    # 2. Define the heuristic values (straight-line distance to Bucharest)
    heuristic_to_bucharest = {
        'Arad': 366, 'Bucharest': 0, 'Craiova': 160, 'Drobeta': 242, 'Eforie': 161,
        'Fagaras': 176, 'Giurgiu': 77, 'Hirsova': 151, 'Iasi': 226, 'Lugoj': 244,
        'Mehadia': 241, 'Neamt': 234, 'Oradea': 380, 'Pitesti': 100,
        'Rimnicu Vilcea': 193, 'Sibiu': 253, 'Timisoara': 329, 'Urziceni': 80,
        'Vaslui': 199, 'Zerind': 374
    }

    # 3. Set the start and goal nodes
    start = 'Arad'
    goal = 'Bucharest'

    # 4. Run the Best-First Search algorithm
    path = best_first_search(romania_graph, start, goal, heuristic_to_bucharest)

    # 5. Print the result
    if path:
        print(f"Path found from '{start}' to '{goal}':")
        print(" -> ".join(path))
        
        # Calculate and print the total cost of the found path
        total_cost = 0
        for i in range(len(path) - 1):
            total_cost += romania_graph[path[i]][path[i+1]]
        print(f"Total path cost: {total_cost}")
    else:
        print(f"No path found from '{start}' to '{goal}'.")