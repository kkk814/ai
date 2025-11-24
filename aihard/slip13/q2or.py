def dfs_recursive(graph, node, visited):
    """
    Implements a recursive Depth-First Search traversal to visit all nodes.

    :param graph: A dictionary representing the graph (adjacency list).
    :param node: The current node to visit.
    :param visited: A set to keep track of nodes that have already been visited.
    """
    # Base case: If the node has not been visited yet
    if node not in visited:
        
        # Print the node to show the order of traversal
        print(node, end=' ')
        
        # Mark the current node as visited by adding it to the set
        visited.add(node)
        
        # --- Recursive Step ---
        # For each neighbor of the current node, recursively call the dfs function
        for neighbor in graph.get(node, []):
            dfs_recursive(graph, neighbor, visited)

# --- Main Program ---
if __name__ == "__main__":
    # 1. Define the directed graph G using a dictionary (adjacency list)
    # The keys are nodes, and the values are lists of nodes they point to.
    graph_g = {
        1: [2, 3],
        2: [4, 5],
        3: [6],
        4: [],
        5: [7],
        6: [7],
        7: []
    }

    # 2. Create an empty set to store visited nodes
    visited_nodes = set()

    # 3. Choose the starting node and start the traversal
    start_node = 1
    print(f"Depth-First Search traversal starting from node '{start_node}':")
    
    # Call the recursive function to begin the search
    dfs_recursive(graph_g, start_node, visited_nodes)
    
    print("\n") # Add a newline for clean output