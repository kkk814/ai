from collections import deque

def water_jug(cap1, cap2, target):
    """
    Solve the 2-jug problem using BFS.
    cap1, cap2: capacities of jug1 and jug2 (positive ints)
    target: desired amount in either jug
    Returns: list of (action, (x,y)) from start to goal, or None if unsolvable
    """
    start = (0, 0)
    if target > max(cap1, cap2):
        return None

    # BFS queue holds (state, path) where path is list of (action, state)
    q = deque([(start, [])])
    visited = set([start])

    while q:
        (x, y), path = q.popleft()

        # check goal
        if x == target or y == target:
            return path

        # generate successors
        successors = []

        # Fill jug1
        successors.append(("Fill Jug1", (cap1, y)))
        # Fill jug2
        successors.append(("Fill Jug2", (x, cap2)))
        # Empty jug1
        successors.append(("Empty Jug1", (0, y)))
        # Empty jug2
        successors.append(("Empty Jug2", (x, 0)))
        # Pour jug1 -> jug2
        pour = min(x, cap2 - y)
        successors.append((f"Pour Jug1->Jug2 ({pour})", (x - pour, y + pour)))
        # Pour jug2 -> jug1
        pour = min(y, cap1 - x)
        successors.append((f"Pour Jug2->Jug1 ({pour})", (x + pour, y - pour)))

        for action, state in successors:
            if state not in visited:
                visited.add(state)
                q.append((state, path + [(action, state)]))

    return None  # no solution


# Example usage
if __name__ == "__main__":
    cap1, cap2, target = 4, 3, 2  # classic example: get 2 liters
    solution = water_jug(cap1, cap2, target)
    if solution is None:
        print("No solution.")
    else:
        print(f"Steps to get {target} liters (jug capacities {cap1},{cap2}):")
        cur = (0,0)
        print("Start:", cur)
        for i, (action, state) in enumerate(solution, 1):
            print(f"{i:2d}. {action:20s} -> {state}")
        print("Goal reached.")
