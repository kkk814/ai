# nearest neighbor greedy approach
def route_cost(route, dist):
    cost = 0
    for i in range(len(route)-1):
        cost += dist[route[i]][route[i+1]]
    return cost

def nearest_neighbor(dist, start=0):
    n = len(dist)
    unvisited = set(range(n))
    route = [start]
    unvisited.remove(start)

    while unvisited:
        last = route[-1]
        # pick nearest unvisited city
        next_city = min(unvisited, key=lambda x: dist[last][x])
        route.append(next_city)
        unvisited.remove(next_city)

    route.append(start)  # return to start
    return route, route_cost(route, dist)


# Example usage
if __name__ == "__main__":
    dist = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]

    route, cost = nearest_neighbor(dist, start=0)
    print("NN route:", route)
    print("Cost:", cost)
