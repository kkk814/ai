def recursive_dfs(graph, current_node, visited):
    """
    Performs a recursive Depth-First Search to visit all nodes in a graph.

    :param graph: A dictionary representing the graph (adjacency list).
    :param current_node: The node to start the current exploration from.
    :param visited: A set to keep track of nodes that have already been visited.
    """
    # 1. Mark the current node as visited and print it.
    visited.add(current_node)
    print(current_node, end=' ')

    # 2. For each neighbor of the current node...
    for neighbor in graph.get(current_node, []):
        # 3. ...if the neighbor has not been visited yet, recursively call the function on it.
        if neighbor not in visited:
            recursive_dfs(graph, neighbor, visited)

# --- Main Program ---
if __name__ == "__main__":
    # Define an undirected graph using an adjacency list.
    # For an undirected graph, if A is connected to B, B must also be connected to A.
    undirected_graph = {
        'A': ['B', 'S'],
        'B': ['A'],
        'S': ['A', 'C', 'G'],
        'C': ['S', 'D', 'E', 'F'],
        'D': ['C'],
        'E': ['C', 'H'],
        'F': ['C', 'G'],
        'G': ['S', 'F', 'H'],
        'H': ['E', 'G']
    }

    # A set to store the visited nodes
    visited_nodes = set()
    
    start_node = 'A'
    
    print(f"Recursive Depth-First Search starting from node '{start_node}':")
    
    # Start the recursive search from the chosen start node
    recursive_dfs(undirected_graph, start_node, visited_nodes)
    
    print("\n")