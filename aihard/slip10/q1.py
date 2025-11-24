import heapq

def prims_algorithm(graph, start_node):
    """
    Finds the Minimum Spanning Tree (MST) using Prim's algorithm.
    
    :param graph: A dictionary representing the graph as an adjacency list.
                  Example: {1: {2: 10, 3: 3}, ...}
    :param start_node: The node (city) from which to start building the MST.
    :return: A tuple containing the list of edges in the MST and the total minimum cost.
    """
    
    # --- Initialization ---
    # The list to store the edges of the final MST
    mst = []
    # A set to keep track of cities already included in the MST
    visited = set([start_node])
    # The priority queue to store edges to be considered.
    # Stores tuples of (cost, from_city, to_city)
    priority_queue = []
    
    # Add all edges from the starting node to the priority queue
    for neighbor, cost in graph[start_node].items():
        heapq.heappush(priority_queue, (cost, start_node, neighbor))
        
    total_cost = 0
    num_cities = len(graph)
    
    # The main loop continues until the MST includes all cities
    while priority_queue and len(visited) < num_cities:
        
        # 1. Get the edge with the smallest cost from the priority queue
        cost, from_city, to_city = heapq.heappop(priority_queue)
        
        # 2. If the destination city is already visited, this edge would form a cycle. Skip it.
        if to_city not in visited:
            
            # 3. Add the new city to our visited set and the edge to our MST
            visited.add(to_city)
            mst.append((from_city, to_city, cost))
            total_cost += cost
            
            # 4. Add all new, outgoing edges from the newly added city to the priority queue
            for neighbor, neighbor_cost in graph[to_city].items():
                if neighbor not in visited:
                    heapq.heappush(priority_queue, (neighbor_cost, to_city, neighbor))
                    
    return mst, total_cost

# --- Main Program ---
if __name__ == "__main__":
    # 1. Define the graph of cities (1 to 7) and connection costs
    # This is an adjacency list representation.
    city_connections = {
        1: {2: 2, 3: 4, 4: 1},
        2: {1: 2, 4: 3, 5: 10},
        3: {1: 4, 4: 2, 6: 5},
        4: {1: 1, 2: 3, 3: 2, 5: 7, 6: 8, 7: 4},
        5: {2: 10, 4: 7, 7: 6},
        6: {3: 5, 4: 8, 7: 1},
        7: {4: 4, 5: 6, 6: 1}
    }
    
    # 2. Choose a starting city (any city will work)
    start_city = 1
    
    # 3. Run Prim's algorithm to find the minimum cost connections
    minimum_spanning_tree, min_cost = prims_algorithm(city_connections, start_city)
    
    # 4. Print the results
    print(f"--- Minimum Cost to Connect All Cities (Prim's Algorithm) ---")
    print(f"Starting from City: {start_city}\n")
    print("Connections to make:")
    for from_c, to_c, cost in minimum_spanning_tree:
        print(f"  Connect City {from_c} to City {to_c} with Cost: {cost}")
        
    print(f"\nTotal Minimum Cost: {min_cost}")