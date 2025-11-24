def dls(graph, current_node, goal_node, depth_limit, path):
    """
    Performs a Depth-Limited Search from the current_node.
    
    :param graph: The graph as an adjacency list.
    :param current_node: The node to start the search from.
    :param goal_node: The node we are searching for.
    :param depth_limit: The maximum depth for this search.
    :param path: The path taken to reach the current_node.
    :return: The path to the goal if found, otherwise None.
    """
    # Add the current node to the path
    path.append(current_node)
    print(f"Visiting: {current_node} (Depth: {len(path)-1})")

    # --- Base Case 1: Goal Found ---
    if current_node == goal_node:
        return path

    # --- Base Case 2: Depth Limit Reached ---
    # We check len(path) - 1 because depth is 0-indexed
    if len(path) - 1 >= depth_limit:
        # We need to remove the current node before returning
        # as this path did not lead to the solution
        path.pop()
        return None

    # --- Recursive Step: Explore Neighbors ---
    for neighbor in graph.get(current_node, []):
        result = dls(graph, neighbor, goal_node, depth_limit, path)
        # If the recursive call found the goal, propagate the result up
        if result is not None:
            return result
    
    # If no neighbor led to the goal, backtrack by removing the current node from the path
    path.pop()
    return None

def iddfs(graph, start_node, goal_node):
    """
    Performs Iterative Deepening Depth-First Search.
    
    :param graph: The graph as an adjacency list.
    :param start_node: The node to start the search from.
    :param goal_node: The node we are searching for.
    :return: The path from start to goal if found, otherwise None.
    """
    depth_limit = 0
    while True:
        print(f"\n--- Searching at Depth Limit: {depth_limit} ---")
        path = []
        result = dls(graph, start_node, goal_node, depth_limit, path)
        
        # If a result is found, the search is successful
        if result is not None:
            return result
        
        # A simple check to prevent infinite loops if goal is not in the graph
        # This can be made more robust, but for a known tree it's sufficient.
        if depth_limit > len(graph):
             return None

        # Increment the depth limit for the next iteration
        depth_limit += 1

# --- Main Program ---
if __name__ == "__main__":
    # Define the tree structure using an adjacency list
    tree = {
        'A': ['B', 'C', 'D'],
        'B': ['E'],
        'C': ['F'],
        'D': ['G'],
        'E': [],
        'F': ['H', 'I'],
        'G': [],  # Goal Node
        'H': [],
        'I': ['J'],
        'J': ['K'],
        'K': []
    }
    
    start_node = 'A'
    goal_node = 'G'
    
    print(f"Starting IDDFS from '{start_node}' to find '{goal_node}'...")
    
    # Run the IDDFS algorithm
    solution_path = iddfs(tree, start_node, goal_node)
    
    # Print the final result
    print("\n" + "="*30)
    if solution_path:
        print(f"Goal Node '{goal_node}' found!")
        print(f"Path: {' -> '.join(solution_path)}")
    else:
        print(f"Goal Node '{goal_node}' not found within the search limits.")
    print("="*30)