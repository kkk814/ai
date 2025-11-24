def _dfs_recursive(graph, node, visited):
    """
    A private helper function for recursive DFS traversal.

    :param graph: A dictionary representing the graph (adjacency list).
    :param node: The current node to visit.
    :param visited: A set to keep track of nodes that have already been visited.
    """
    # If the node has already been visited, we backtrack.
    if node in visited:
        return

    # Process the current node: print it and mark it as visited.
    print(node, end=' ')
    visited.add(node)
    
    # --- Recursive Step ---
    # For each neighbor of the current node, recursively call the helper.
    for neighbor in graph.get(node, []):
        _dfs_recursive(graph, neighbor, visited)

def traverse_dfs(graph, start_node):
    """
    Initializes and starts the DFS traversal from a given start node.
    """
    print(f"Depth First Search traversal starting from node '{start_node}':")
    visited_nodes = set()
    _dfs_recursive(graph, start_node, visited_nodes)
    print("\n") # For clean output

# --- Main Program ---
def main():
    """Main function to define the graph and run the traversal."""
    # 1. Define the graph G using a dictionary (adjacency list)
    # The keys are nodes, and the values are lists of their neighbors.
    graph_g = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'], # Added an edge from E to F to show a more complex traversal
        'F': []
    }

    # 2. Choose the starting node and start the traversal
    traverse_dfs(graph_g, start_node='A')

# This standard Python construct ensures that main() is called only when
# the script is executed directly.
if __name__ == "__main__":
    main()
