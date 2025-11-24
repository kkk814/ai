def dfs_find_path(graph, start_node, goal_node, visited=None, path=None):
    """
    Finds a path from a start to a goal node using recursive Depth-First Search.

    :param graph: A dictionary representing the graph (adjacency list).
    :param start_node: The node to start the search from.
    :param goal_node: The node we are trying to find.
    :param visited: A set to keep track of visited nodes to avoid cycles.
    :param path: A list representing the current path from the start_node.
    :return: A list representing the path if found, otherwise None.
    """
    
    # On the first call, initialize the visited set and path list.
    if visited is None:
        visited = set()
    if path is None:
        path = []

    # Mark the current node as visited and add it to the current path.
    visited.add(start_node)
    path = path + [start_node]
    
    # Print the current node being visited to trace the algorithm's steps.
    print(f"Visiting node: {start_node}")

    # --- Base Case: Check if the current node is the goal ---
    if start_node == goal_node:
        return path  # We found the path!

    # --- Recursive Step: Explore neighbors ---
    # Go through all neighbors of the current node.
    for neighbor in graph.get(start_node, []):
        # If the neighbor has not been visited yet, recursively call dfs.
        if neighbor not in visited:
            # The recursive call explores this neighbor's branch.
            result_path = dfs_find_path(graph, neighbor, goal_node, visited, path)
            
            # If the recursive call found the goal, it will return a path.
            # We must pass this result back up the chain of calls.
            if result_path:
                return result_path
    
    # If the loop finishes, it means no path was found from this node.
    # This will implicitly return None, causing the algorithm to backtrack.

# --- Main Program ---
if __name__ == "__main__":
    # 1. Define the directed graph using an adjacency list.
    # The keys are nodes, and the values are lists of nodes they point to.
    my_graph = {
        1: [],
        2: [1, 3, 6],
        3: [5],
        4: [5],
        5: [7],
        6: [2], # This creates a cycle to demonstrate the need for 'visited'
        7: []   # Goal node
    }
    
    # 2. Set the initial and goal nodes.
    initial_node = 2
    goal_node = 7
    
    print(f"Starting Depth-First Search from node {initial_node} to find node {goal_node}\n")
    
    # 3. Run the DFS algorithm.
    found_path = dfs_find_path(my_graph, initial_node, goal_node)
    
    # 4. Print the final result.
    print("\n--- Search Complete ---")
    if found_path:
        print(f"Path found: {' -> '.join(map(str, found_path))}")
    else:
        print(f"No path found from node {initial_node} to node {goal_node}.")
