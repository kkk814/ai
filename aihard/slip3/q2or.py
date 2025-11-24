import heapq

# The goal state of the puzzle
GOAL_STATE = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
GOAL_STATE_TUPLE = tuple(map(tuple, GOAL_STATE))

# --- Helper Functions ---

def print_puzzle(state):
    """Prints the puzzle board in a user-friendly format."""
    print("-" * 13)
    for row in state:
        print(f"| {' | '.join(map(str, row))} |".replace('0', ' '))
    print("-" * 13)

def get_manhattan_distance(state):
    """Calculates the Manhattan distance heuristic for a given state."""
    distance = 0
    for r in range(3):
        for c in range(3):
            tile = state[r][c]
            if tile != 0:
                # Find the goal position for this tile
                goal_r, goal_c = divmod(tile - 1, 3)
                # Add the distance
                distance += abs(r - goal_r) + abs(c - goal_c)
    return distance

def get_neighbors(state):
    """Generates all valid successor states from the current state."""
    neighbors = []
    # Find the position of the blank tile (0)
    blank_pos = None
    for r in range(3):
        for c in range(3):
            if state[r][c] == 0:
                blank_pos = (r, c)
                break
        if blank_pos:
            break
    
    r, c = blank_pos
    # Possible moves: Up, Down, Left, Right
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        # Check if the new position is within the grid
        if 0 <= nr < 3 and 0 <= nc < 3:
            # Create a new state by swapping the blank tile
            new_state = [row[:] for row in state]
            new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
            neighbors.append(new_state)
            
    return neighbors

def solve_8_puzzle(initial_state):
    """
    Solves the 8-puzzle problem using the A* search algorithm.
    :param initial_state: The starting 3x3 configuration of the puzzle.
    :return: A list of states representing the solution path, or None if not solvable.
    """
    # Priority queue: (f_score, g_score, state, path)
    priority_queue = []
    
    g_score = 0
    h_score = get_manhattan_distance(initial_state)
    f_score = g_score + h_score
    
    # Start with the initial state
    heapq.heappush(priority_queue, (f_score, g_score, initial_state, [initial_state]))
    
    # Set to keep track of visited states to avoid cycles
    visited = set()
    visited.add(tuple(map(tuple, initial_state)))

    while priority_queue:
        # Get the state with the lowest f_score
        _, g, current_state, path = heapq.heappop(priority_queue)

        # --- Goal Check ---
        if tuple(map(tuple, current_state)) == GOAL_STATE_TUPLE:
            return path  # Solution found!

        # --- Explore Neighbors ---
        for neighbor in get_neighbors(current_state):
            neighbor_tuple = tuple(map(tuple, neighbor))
            
            if neighbor_tuple not in visited:
                visited.add(neighbor_tuple)
                
                # Calculate scores for the neighbor
                new_g = g + 1
                new_h = get_manhattan_distance(neighbor)
                new_f = new_g + new_h
                
                # Add the neighbor to the priority queue
                new_path = path + [neighbor]
                heapq.heappush(priority_queue, (new_f, new_g, neighbor, new_path))
    
    return None # No solution found

# --- Main Program ---
if __name__ == "__main__":
    # Example initial state (must be solvable)
    # 0 represents the blank space
    initial_state = [
        [1, 2, 3],
        [4, 0, 5],
        [7, 8, 6]
    ]

    print("Initial State:")
    print_puzzle(initial_state)
    
    print("\nSolving puzzle...")
    solution_path = solve_8_puzzle(initial_state)

    if solution_path:
        print(f"\nSolution found in {len(solution_path) - 1} moves!")
        for i, state in enumerate(solution_path):
            print(f"\n--- Move {i} ---")
            print_puzzle(state)
    else:
        print("This puzzle is not solvable.")
