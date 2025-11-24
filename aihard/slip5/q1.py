

def dijkstra_simple(graph, start_node):
    """
    A simpler implementation of Dijkstra's algorithm without a priority queue.
    
    :param graph: A dictionary representing the graph as an adjacency list.
    :param start_node: The node from which to start the search.
    :return: A tuple containing dictionaries for distances and predecessors.
    """
    
    # 1. Initialize distances and track unvisited nodes
    distances = {node: float('inf') for node in graph}
    distances[start_node] = 0
    predecessors = {node: None for node in graph}
    
    unvisited_nodes = list(graph.keys())

    # Loop until all nodes have been visited
    while unvisited_nodes:
        
        # 2. Find the unvisited node with the smallest known distance
        min_distance = float('inf')
        closest_node = None
        for node in unvisited_nodes:
            if distances[node] < min_distance:
                min_distance = distances[node]
                closest_node = node

        # If the smallest distance is infinity, the remaining nodes are unreachable
        if closest_node is None:
            break

        # 3. Remove the closest node from the unvisited list
        unvisited_nodes.remove(closest_node)

        # 4. For the current node, consider all of its unvisited neighbors
        for neighbor, weight in graph[closest_node].items():
            # Calculate the distance to the neighbor through the current node
            distance_through_current = distances[closest_node] + weight
            
            # If we found a shorter path to the neighbor, update it
            if distance_through_current < distances[neighbor]:
                distances[neighbor] = distance_through_current
                predecessors[neighbor] = closest_node
                
    return distances, predecessors

def reconstruct_path(predecessors, start_node, end_node):
    """Reconstructs the shortest path from the predecessors dictionary."""
    path = []
    current_node = end_node
    while current_node is not None:
        path.insert(0, current_node)
        current_node = predecessors[current_node]
    
    # A valid path must not be empty and must start with the start_node.
    if path and path[0] == start_node:
        return path
    return None

# --- Main Program ---
if __name__ == "__main__":
    # Define the weighted graph
    my_graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
    }
    
    source_node = 'A'
    
    # Run the simplified algorithm
    shortest_distances, path_predecessors = dijkstra_simple(my_graph, source_node)
    
    # Print the results
    print(f"Shortest paths from source node '{source_node}': \n")
    for node, distance in shortest_distances.items():
        path = reconstruct_path(path_predecessors, source_node, node)
        print(f"  -> To '{node}':")
        print(f"     Distance: {distance}")
        if path:
            print(f"     Path: {' -> '.join(path)}")
        else:
            print(f"     Path: Not reachable")