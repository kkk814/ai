def dfs_recursive(graph, current_node, goal_node, visited, path):
    """
    Helper function to perform the recursive search with backtracking.
    """
    # Mark the current node as visited and add it to the path
    visited.add(current_node)
    path.append(current_node)

    # Print the current node being visited to trace the algorithm's steps
    print(f"Visiting node: {current_node}")

    # Base Case: Check if the current node is the goal
    if current_node == goal_node:
        return True  # Signal that the path has been found

    # Recursive Step: Explore neighbors
    for neighbor in graph.get(current_node, []):
        if neighbor not in visited:
            # If the recursive call finds the goal, propagate the success
            if dfs_recursive(graph, neighbor, goal_node, visited, path):
                return True

    # Backtrack: If no path was found from this node, remove it from the path
    path.pop()
    return False # Signal that this path was a dead end

def find_path_dfs(graph, start_node, goal_node):
    """
    Initializes and runs a Depth First Search to find a path.

    :param graph: A dictionary representing the graph (adjacency list).
    :param start_node: The node to start the search from.
    :param goal_node: The node we are trying to find.
    :return: A list representing the path if found, otherwise None.
    """
    visited = set()
    path = []
    
    # Start the recursive search
    path_found = dfs_recursive(graph, start_node, goal_node, visited, path)

    if path_found:
        return path
    else:
        return None

# --- Main Program ---

# 1. Define the graph G using a dictionary (adjacency list)
# The keys are nodes, and the values are lists of their neighbors.
graph_g = {
    1: [2, 3],
    2: [4, 5],
    3: [6],
    4: [],
    5: [7],
    6: [8],  # Path to goal
    7: [8],  # Another path to goal
    8: []    # Goal node
}

# 2. Set the initial and goal nodes
initial_node = 1
goal_node = 8

print(f"Starting Depth First Search from node {initial_node} to find node {goal_node}\n")

# 3. Run the DFS algorithm
found_path = find_path_dfs(graph_g, initial_node, goal_node)

# 4. Print the final result
print("\n--- Search Complete ---")
if found_path:
    print(f"Path found: {' -> '.join(map(str, found_path))}")
else:
    print(f"No path found from node {initial_node} to node {goal_node}")
