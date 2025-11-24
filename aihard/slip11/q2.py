from collections import deque

def bfs_find_path(graph, start_node, goal_node):
    """
    Finds the shortest path from a start to a goal node using BFS.
    
    :param graph: A dictionary representing the graph as an adjacency list.
    :param start_node: The node to start the search from.
    :param goal_node: The node we are trying to find.
    :return: A list representing the shortest path, or None if no path is found.
    """
    
    # A set to keep track of visited nodes to avoid cycles and redundant processing.
    visited = set()
    
    # The queue for BFS will store tuples of (node, path_to_node).
    queue = deque([(start_node, [start_node])])
    
    # Mark the start node as visited.
    visited.add(start_node)
    
    while queue:
        # Dequeue the current node and the path it took to get here.
        current_node, path = queue.popleft()
        
        # --- Goal Check ---
        if current_node == goal_node:
            return path  # We found the shortest path!

        # --- Explore Neighbors ---
        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                # Create the new path by extending the current path.
                new_path = path + [neighbor]
                queue.append((neighbor, new_path))
                
    # If the queue becomes empty and we haven't found the goal, no path exists.
    return None

# --- Main Program ---
if __name__ == "__main__":
    # 1. Define the directed graph using an adjacency list.
    # The keys are nodes, and the values are lists of nodes they point to.
    my_graph = {
        1: [2, 3, 5],
        2: [4],
        3: [6],
        4: [],
        5: [7],
        6: [8],
        7: [6, 8], # Node 7 points to both 6 and 8
        8: []      # Goal node
    }
    
    # 2. Set the initial and goal nodes.
    initial_node = 1
    goal_node = 8
    
    print(f"Searching for a path from node {initial_node} to node {goal_node} using BFS...")
    
    # 3. Run the BFS algorithm to find the path.
    found_path = bfs_find_path(my_graph, initial_node, goal_node)
    
    # 4. Print the final result.
    if found_path:
        print("\n--- Path Found! ---")
        print(f"The shortest path is: {' -> '.join(map(str, found_path))}")
    else:
        print(f"\nNo path found from node {initial_node} to node {goal_node}.")
