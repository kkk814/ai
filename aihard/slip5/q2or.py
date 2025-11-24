from itertools import permutations
import sys

def travelling_salesman_problem(graph, start_node):
    """
    Solves the Travelling Salesman Problem using a brute-force approach.
    
    :param graph: A 2D list representing the distance matrix between cities.
                  graph[i][j] is the distance from city i to city j.
    :param start_node: The city to start and end the tour.
    :return: A tuple containing the minimum cost and the best path.
    """
    
    # Get the number of cities in the graph
    num_cities = len(graph)
    
    # Create a list of all cities to visit, other than the start_node
    other_cities = [i for i in range(num_cities) if i != start_node]
    
    # --- Initialize variables to store the best path found so far ---
    min_path_cost = sys.maxsize # Represents infinity
    best_path = None
    
    # --- Generate all possible permutations of the other cities ---
    all_possible_paths = permutations(other_cities)
    
    # --- Loop through every possible path ---
    for path in all_possible_paths:
        
        # --- Calculate the cost of the current path ---
        current_path_cost = 0
        last_city = start_node
        
        # Add the cost from the start_node to the first city in the permutation
        # and then between each city in the permutation
        for city in path:
            current_path_cost += graph[last_city][city]
            last_city = city
            
        # Add the cost from the last city back to the start_node
        current_path_cost += graph[last_city][start_node]
        
        # --- Check if this path is the best one found so far ---
        if current_path_cost < min_path_cost:
            min_path_cost = current_path_cost
            # Construct the full path for display
            best_path = [start_node] + list(path) + [start_node]
            
    return min_path_cost, best_path

# --- Main Program ---
if __name__ == "__main__":
    # 1. Define the graph as a distance matrix
    # The value at graph[i][j] is the distance from city i to city j
    # A value of 0 means the city is the same
    distance_matrix = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]
    
    # Cities are represented by their index: 0, 1, 2, 3
    
    # 2. Choose the starting city
    start_city = 0
    
    # 3. Solve the problem
    min_cost, path = travelling_salesman_problem(distance_matrix, start_city)
    
    # 4. Print the results
    print("--- Travelling Salesman Problem ---")
    if path:
        print(f"The shortest path starts and ends at city {start_city}.")
        print(f"Path: {' -> '.join(map(str, path))}")
        print(f"Minimum Cost: {min_cost}")
    else:
        print("Could not find a solution.")