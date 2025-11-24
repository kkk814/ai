def find_parent(parent_map, node):
    """Finds the root parent of the set containing a node (with path compression)."""
    if parent_map[node] == node:
        return node
    # Path compression for efficiency: set the parent directly to the root
    parent_map[node] = find_parent(parent_map, parent_map[node])
    return parent_map[node]

def union_sets(parent_map, rank_map, node1, node2):
    """Merges the two sets containing node1 and node2 (union by rank)."""
    root1 = find_parent(parent_map, node1)
    root2 = find_parent(parent_map, node2)

    if root1 != root2:
        # Attach the smaller rank tree under the root of the high rank tree
        if rank_map[root1] > rank_map[root2]:
            parent_map[root2] = root1
        else:
            parent_map[root1] = root2
            if rank_map[root1] == rank_map[root2]:
                rank_map[root2] += 1
        return True
    return False

# --- Kruskal's Algorithm Implementation ---

def kruskal_algorithm(graph_edges, num_nodes):
    """
    Finds the Minimum Spanning Tree using Kruskal's algorithm.
    
    :param graph_edges: A list of edges, where each edge is a tuple (cost, node1, node2).
    :param num_nodes: The total number of nodes in the graph.
    :return: A tuple containing the list of edges in the MST and its total cost.
    """
    # 1. Sort all edges in non-decreasing order of their cost.
    sorted_edges = sorted(graph_edges)
    
    mst = []
    total_cost = 0
    
    # Initialize parent and rank maps for the Union-Find structure
    parent = {i: i for i in range(num_nodes)}
    rank = {i: 0 for i in range(num_nodes)}
    
    num_edges_in_mst = 0
    
    # 2. Iterate through the sorted edges
    for cost, node1, node2 in sorted_edges:
        # 3. Check if including this edge creates a cycle
        # union_sets returns True if the nodes were in different sets (no cycle)
        if union_sets(parent, rank, node1, node2):
            # 4. If no cycle, add the edge to the MST
            mst.append((node1, node2, cost))
            total_cost += cost
            num_edges_in_mst += 1
            
            # Stop when the MST is complete (has V-1 edges)
            if num_edges_in_mst == num_nodes - 1:
                break
                
    return mst, total_cost

# --- Main Program ---
if __name__ == "__main__":
    # Define cities and a mapping to integer indices
    cities = ['a', 'b', 'c', 'd', 'e', 'f']
    city_map = {city: i for i, city in enumerate(cities)}
    num_cities = len(cities)

    # Define the graph connections as a list of (cost, city1, city2)
    connections = [
        (4, 'a', 'b'),
        (2, 'a', 'c'),
        (5, 'b', 'c'),
        (10, 'b', 'd'),
        (3, 'c', 'e'),
        (8, 'c', 'd'),
        (7, 'd', 'e'),
        (9, 'd', 'f'),
        (6, 'e', 'f')
    ]
    
    # Convert city names in connections to integer indices
    indexed_connections = [(cost, city_map[c1], city_map[c2]) for cost, c1, c2 in connections]
    
    # Run Kruskal's algorithm
    minimum_spanning_tree, min_cost = kruskal_algorithm(indexed_connections, num_cities)
    
    # Print the results
    print("--- Minimum Cost to Connect All Cities (Kruskal's Algorithm) ---")
    print("\nConnections to make in the Minimum Spanning Tree:")
    for node1_idx, node2_idx, cost in minimum_spanning_tree:
        # Convert indices back to city names for display
        city1 = cities[node1_idx]
        city2 = cities[node2_idx]
        print(f"  Connect City '{city1}' to City '{city2}' with Cost: {cost}")
        
    print(f"\nTotal Minimum Cost: {min_cost}")