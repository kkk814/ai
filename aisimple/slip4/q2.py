import math

def ao_star(graph, h, start):
    """
    graph: dict node -> list of (children_list, alt_cost)
    h: dict node -> heuristic estimate (goal/terminal nodes should have 0)
    start: start node
    Returns: (solution_dict, cost) where solution_dict maps node -> chosen (children, alt_cost)
    """
    # bookkeeping
    solved = {}          # node -> True/False
    cost = dict(h)       # cost estimates (start with heuristics)
    solution = {}        # node -> chosen alternative (children, alt_cost)

    def is_terminal(node):
        return len(graph.get(node, [])) == 0

    def expand(node):
        # If terminal, mark solved with cost 0 (heuristic should be 0)
        if is_terminal(node):
            solved[node] = True
            cost[node] = 0
            return

        # 1) Choose best alternative using current cost estimates
        best_alt = None
        best_est = math.inf
        for children, alt_cost in graph[node]:
            est = alt_cost + sum(cost.get(ch, math.inf) for ch in children)
            if est < best_est:
                best_est = est
                best_alt = (children, alt_cost)

        # update cost estimate and tentative chosen alternative
        cost[node] = best_est
        solution[node] = best_alt

        # 2) Try to expand children of the chosen alternative
        all_children_solved = True
        for child in best_alt[0]:
            if not solved.get(child, False):
                expand(child)
            if not solved.get(child, False):
                all_children_solved = False

        # 3) After expanding children, recompute exact costs for alternatives
        #    If chosen alternative now has all children solved, mark node solved.
        best_exact = math.inf
        best_exact_alt = None
        for children, alt_cost in graph[node]:
            # if any child has no exact cost yet, this alt cannot be exact
            if any(ch not in cost or cost[ch] == math.inf for ch in children):
                continue
            exact = alt_cost + sum(cost[ch] for ch in children)
            if exact < best_exact:
                best_exact = exact
                best_exact_alt = (children, alt_cost)

        if best_exact_alt is not None:
            # we have an exact best alternative (all children had exact costs)
            cost[node] = best_exact
            solution[node] = best_exact_alt
            # node solved if all children of best_exact_alt are solved
            if all(solved.get(ch, False) for ch in best_exact_alt[0]):
                solved[node] = True

    # iterate expand until start is solved or no progress (defensive)
    prev_cost = None
    while not solved.get(start, False):
        expand(start)
        # detect no-progress infinite loop (shouldn't happen with admissible heuristics)
        if prev_cost == cost.get(start):
            break
        prev_cost = cost.get(start)

    return solution, cost.get(start, math.inf)


# -----------------------
# Example usage:

if __name__ == "__main__":
    # Example AND-OR graph:
    # A -> alt1: [B, C] cost 1
    #   -> alt2: [D]    cost 2
    # B -> alt: [E] cost 3
    # C -> terminal (goal)
    # D -> alt: [F] cost 1
    # E, F -> terminal (goal)
    graph = {
        'A': [ (['B','C'], 1), (['D'], 2) ],
        'B': [ (['E'], 3) ],
        'C': [],  # terminal goal
        'D': [ (['F'], 1) ],
        'E': [],  # terminal goal
        'F': []   # terminal goal
    }

    # heuristic (initial estimates). Terminal nodes have heuristic 0.
    h = {
        'A': 2,
        'B': 3,
        'C': 0,
        'D': 2,
        'E': 0,
        'F': 0
    }

    solution, total_cost = ao_star(graph, h, 'A')

    print("Total cost for start 'A':", total_cost)
    print("Solution choices (node -> (children, alt_cost)):")
    for node, alt in solution.items():
        print(f"  {node} -> {alt}")
