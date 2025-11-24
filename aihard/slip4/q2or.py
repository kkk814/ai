from collections import deque

def water_jug_solver(jug1_cap, jug2_cap, target):
    """
    Solves the Water Jug problem using Breadth-First Search (BFS).

    :param jug1_cap: The capacity of the first jug.
    :param jug2_cap: The capacity of the second jug.
    :param target: The target amount of water to be measured.
    :return: A list of states (path) to the solution, or None if no solution exists.
    """
    
    # A set to keep track of visited states to avoid cycles and redundant work.
    # A state is represented by a tuple (amount_in_jug1, amount_in_jug2).
    visited = set()
    
    # The queue for BFS will store tuples of (state, path).
    # 'state' is the current water level in the jugs.
    # 'path' is the list of states taken to get here.
    queue = deque()
    
    # --- Initial State ---
    initial_state = (0, 0)
    queue.append((initial_state, [initial_state]))
    visited.add(initial_state)

    while queue:
        # Get the current state and the path to it
        (current_j1, current_j2), path = queue.popleft()

        # --- Goal Check ---
        # If we've reached the target amount in either jug, we're done.
        if current_j1 == target or current_j2 == target:
            return path

        # --- Generate all possible next states ---
        # A list of potential next states
        next_states = []

        # 1. Fill Jug 1
        next_states.append((jug1_cap, current_j2))
        # 2. Fill Jug 2
        next_states.append((current_j1, jug2_cap))
        # 3. Empty Jug 1
        next_states.append((0, current_j2))
        # 4. Empty Jug 2
        next_states.append((current_j1, 0))

        # 5. Pour from Jug 1 to Jug 2
        pour_amount = min(current_j1, jug2_cap - current_j2)
        next_states.append((current_j1 - pour_amount, current_j2 + pour_amount))
        
        # 6. Pour from Jug 2 to Jug 1
        pour_amount = min(current_j2, jug1_cap - current_j1)
        next_states.append((current_j1 + pour_amount, current_j2 - pour_amount))

        # --- Add new, unvisited states to the queue ---
        for state in next_states:
            if state not in visited:
                new_path = path + [state]
                visited.add(state)
                queue.append((state, new_path))
                
    # If the queue becomes empty and we haven't found a solution
    return None

# --- Main Program ---
if __name__ == "__main__":
    # Problem parameters: Jugs with 4-liter and 3-liter capacities
    JUG1_CAPACITY = 4
    JUG2_CAPACITY = 3
    TARGET_AMOUNT = 2

    print(f"Solving Water Jug problem for:")
    print(f"  Jug 1 Capacity: {JUG1_CAPACITY}L")
    print(f"  Jug 2 Capacity: {JUG2_CAPACITY}L")
    print(f"  Target Amount:  {TARGET_AMOUNT}L\n")

    # Find the solution path
    solution_path = water_jug_solver(JUG1_CAPACITY, JUG2_CAPACITY, TARGET_AMOUNT)

    # Print the result
    if solution_path:
        print("--- Solution Found! ---")
        print(f"Shortest path has {len(solution_path) - 1} steps.")
        for i, state in enumerate(solution_path):
            print(f"Step {i}: Jug 1 has {state[0]}L, Jug 2 has {state[1]}L")
    else:
        print("No solution found for the given parameters.")