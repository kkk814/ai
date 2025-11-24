from collections import deque

def is_valid_state(state):
    """
    Checks if a given state is valid according to the problem's rules.
    A state is (missionaries_left, cannibals_left, boat_position).
    """
    missionaries_left, cannibals_left, boat_pos = state
    
    # Calculate the number of people on the right bank
    missionaries_right = 3 - missionaries_left
    cannibals_right = 3 - cannibals_left

    # Check for invalid numbers (e.g., negative or more than 3)
    if not (0 <= missionaries_left <= 3 and 0 <= cannibals_left <= 3):
        return False

    # Check the "cannibals outnumber missionaries" rule on both banks
    # If there's at least one missionary on the left, check the rule
    if missionaries_left > 0 and cannibals_left > missionaries_left:
        return False
    # If there's at least one missionary on the right, check the rule
    if missionaries_right > 0 and cannibals_right > missionaries_right:
        return False
        
    # If all checks pass, the state is valid
    return True

def get_next_states(current_state):
    """Generates all valid successor states from the current state."""
    next_states = []
    m_left, c_left, boat_pos = current_state
    
    # Possible moves: (missionaries_to_move, cannibals_to_move)
    possible_moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    
    for m_move, c_move in possible_moves:
        if boat_pos == 1: # Boat is on the left, moving to the right
            new_state = (m_left - m_move, c_left - c_move, 0)
        else: # Boat is on the right, moving to the left
            new_state = (m_left + m_move, c_left + c_move, 1)
        
        # Add the state only if it is valid
        if is_valid_state(new_state):
            next_states.append(new_state)
            
    return next_states

def solve_missionaries_cannibals():
    """
    Solves the Missionaries and Cannibals problem using Breadth-First Search.
    """
    # Initial state: (3 missionaries, 3 cannibals, boat on the left)
    initial_state = (3, 3, 1)
    # Goal state: (0 missionaries, 0 cannibals, boat on the right)
    goal_state = (0, 0, 0)
    
    # A set to keep track of visited states to avoid cycles
    visited = set()
    
    # The queue for BFS will store tuples of (state, path_to_state)
    queue = deque([(initial_state, [initial_state])])
    visited.add(initial_state)

    while queue:
        current_state, path = queue.popleft()

        # --- Goal Check ---
        if current_state == goal_state:
            return path  # Solution found!

        # --- Generate and explore next states ---
        for next_state in get_next_states(current_state):
            if next_state not in visited:
                visited.add(next_state)
                new_path = path + [next_state]
                queue.append((next_state, new_path))
                
    # If the queue becomes empty and no solution was found
    return None

# --- Main Program Execution ---
if __name__ == "__main__":
    print("--- Solving the Missionaries and Cannibals Problem ---")
    solution = solve_missionaries_cannibals()

    if solution:
        print(f"\nSolution found in {len(solution) - 1} steps!")
        print("Path from Left Bank -> Right Bank:")
        print(" (M_left, C_left, Boat_pos)")
        print("-" * 30)
        for i, state in enumerate(solution):
            print(f"Step {i}: {state}")
    else:
        print("\nNo solution found.")