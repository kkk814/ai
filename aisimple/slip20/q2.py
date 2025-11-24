import math

def ao_star(graph, h, start):
    """
    graph: dict node -> list of (children_list, alt_cost)
    h: dict node -> heuristic estimate (terminal nodes should have 0)
    start: start node
    Returns: (solution_dict, total_cost)
    """
    cost = dict(h)          # current cost estimates (start with heuristics)
    solved = {}             # node -> True/False
    solution = {}           # node -> chosen alternative (children_list, alt_cost)

    def is_terminal(n):
        return len(graph.get(n, [])) == 0

    def expand(n):
        # terminal nodes are solved with cost 0
        if is_terminal(n):
            cost[n] = 0
            solved[n] = True
            return

        # pick best alternative under current estimates
        best_alt = None
        best_est = math.inf
        for children, a_cost in graph[n]:
            est = a_cost + sum(cost.get(c, math.inf) for c in children)
            if est < best_est:
                best_est = est
                best_alt = (children, a_cost)

        if best_alt is None:
            return

        cost[n] = best_est
        solution[n] = best_alt

        # expand children of chosen alternative
        for c in best_alt[0]:
            if not solved.get(c, False):
                expand(c)

        # if chosen alternative now has all children solved, compute exact cost and mark solved
        if all(solved.get(c, False) for c in best_alt[0]):
            exact = best_alt[1] + sum(cost[c] for c in best_alt[0])
            cost[n] = exact
            solution[n] = best_alt
            solved[n] = True

    # Iteratively expand until start is solved or no progress
    prev = None
    while not solved.get(start, False):
        expand(start)
        if prev == cost.get(start):
            break
        prev = cost.get(start)

    return solution, cost.get(start, math.inf)


# ---------------- Example ----------------
if __name__ == "__main__":
    # Simple AND-OR graph example
    graph = {
        'A': [ (['B','C'], 1), (['D'], 2) ],
        'B': [ (['E'], 3) ],
        'C': [],    # terminal
        'D': [ (['F'], 1) ],
        'E': [],    # terminal
        'F': []     # terminal
    }
    # heuristic estimates (terminals = 0)
    h = {'A': 2, 'B': 3, 'C': 0, 'D': 2, 'E': 0, 'F': 0}

    sol, total = ao_star(graph, h, 'A')
    print("Total cost for A:", total)
    print("Solution choices (node -> (children, alt_cost)):")
    for node, alt in sol.items():
        print(f"  {node} -> {alt}")
