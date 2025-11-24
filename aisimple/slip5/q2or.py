import itertools

def tsp_bruteforce(distance_matrix):
    n = len(distance_matrix)
    cities = range(n)

    best_cost = float('inf')
    best_path = None

    # Try all permutations except fixing first city
    for perm in itertools.permutations(cities[1:]):
        path = (0,) + perm + (0,)  # start and end at city 0
        cost = 0
        
        # calculate cost of this path
        for i in range(len(path)-1):
            cost += distance_matrix[path[i]][path[i+1]]

        # update best path
        if cost < best_cost:
            best_cost = cost
            best_path = path

    return best_path, best_cost


# ----------------------------
# Example with 4 cities

distance_matrix = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

path, cost = tsp_bruteforce(distance_matrix)

print("Shortest Path:", path)
print("Minimum Cost:", cost)
