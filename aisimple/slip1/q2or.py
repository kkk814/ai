from collections import deque

# All possible room locations
LOCATIONS = ["door", "window", "banana"]

# Operators
def get_successors(state):
    monkey, box, on_box, has_banana = state
    successors = []

    # 1. Monkey walks to any location
    for loc in LOCATIONS:
        if loc != monkey:
            successors.append(("Walk to " + loc,
                (loc, box, False, has_banana)
            ))

    # 2. Monkey pushes the box (only if at the same position and not on box)
    if monkey == box and not on_box:
        for loc in LOCATIONS:
            if loc != box:
                successors.append(("Push box to " + loc,
                    (loc, loc, False, has_banana)
                ))

    # 3. Monkey climbs onto the box
    if monkey == box and not on_box:
        successors.append(("Climb on box",
            (monkey, box, True, has_banana)
        ))

    # 4. Monkey grabs the banana (must be on box under banana)
    if monkey == "banana" and box == "banana" and on_box:
        successors.append(("Grab banana",
            (monkey, box, on_box, True)
        ))

    return successors


def bfs(initial, goal):
    queue = deque([(initial, [])])
    visited = set()

    while queue:
        state, path = queue.popleft()

        if state in visited:
            continue
        visited.add(state)

        # Goal check
        if state == goal:
            return path

        # Explore successors
        for action, new_state in get_successors(state):
            queue.append((new_state, path + [action]))

    return None


# ------------------------------------------
# Initial and Goal States
initial_state = ("door", "window", False, False)
goal_state = ("banana", "banana", True, True)

# Run BFS
solution = bfs(initial_state, goal_state)

print("Solution steps:\n")
for step in solution:
    print("→", step) 
