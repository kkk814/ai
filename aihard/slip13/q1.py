from collections import deque

def bfs(graph, start_node):
    """
    Performs a Breadth-First Search traversal on a graph.
    
    :param graph: A dictionary representing the graph as an adjacency list.
    :param start_node: The node from which to begin the traversal.
    :return: A list of nodes in the order they were visited.
    """
    
    # A set to keep track of all visited nodes to avoid cycles and redundant visits.
    visited = set()
    
    # A queue for BFS. We start with the start_node.
    queue = deque([start_node])
    
    # Mark the start node as visited.
    visited.add(start_node)
    
    # A list to store the order of traversal.
    traversal_order = []
    
    # The main loop continues as long as there are nodes in the queue to visit.
    while queue:
        
        # Dequeue a vertex from the front of the queue.
        current_node = queue.popleft()
        traversal_order.append(current_node)
        
        # Get all adjacent vertices of the dequeued vertex.
        # If an adjacent has not been visited, then mark it visited and enqueue it.
        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                
    return traversal_order

# --- Main Program ---
if __name__ == "__main__":
    # 1. Define the graph using an adjacency list (dictionary).
    # The keys are nodes, and the values are lists of their neighbors.
    my_graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['E', 'F'],
        'D': [],
        'E': [],
        'F': []
    }
    
    # 2. Choose the starting node for the traversal.
    start_node = 'A'
    
    print(f"Breadth-First Search traversal starting from node '{start_node}':")
    
    # 3. Run the BFS algorithm.
    bfs_path = bfs(my_graph, start_node)
    
    # 4. Print the result.
    print(" -> ".join(bfs_path))