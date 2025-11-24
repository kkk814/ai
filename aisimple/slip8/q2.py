import heapq

GOAL = (1,2,3,4,5,6,7,8,0)           # goal state
GOAL_POS = {val: (idx // 3, idx % 3) for idx, val in enumerate(GOAL)}

def manhattan(state):
    """Return Manhattan distance of state to GOAL."""
    dist = 0
    for idx, tile in enumerate(state):
        if tile == 0:
            continue
        r, c = divmod(idx, 3)
        gr, gc = GOAL_POS[tile]
        dist += abs(r - gr) + abs(c - gc)
    return dist

def neighbors(state):
    """Yield (neighbor_state, action) from current state."""
    idx0 = state.index(0)
    r, c = divmod(idx0, 3)
    moves = []
    for dr, dc, action in [(-1,0,'Up'), (1,0,'Down'), (0,-1,'Left'), (0,1,'Right')]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            nidx = nr * 3 + nc
            lst = list(state)
            lst[idx0], lst[nidx] = lst[nidx], lst[idx0]
            moves.append((tuple(lst), action))
    return moves

def reconstruct(came_from, action_from, current):
    path = []
    actions = []
    while current in came_from:
        path.append(current)
        actions.append(action_from[current])
        current = came_from[current]
    path.append(current)  # start
    path.reverse()
    actions.reverse()
    return path, actions

def a_star(start):
    """Return (path_states, actions) or (None, None) if unsolvable/not found."""
    if start == GOAL:
        return [start], []

    open_heap = []
    g = {start: 0}
    f = {start: manhattan(start)}
    heapq.heappush(open_heap, (f[start], 0, start))  # (f, tie-breaker, state)
    came_from = {}
    action_from = {}
    closed = set()
    counter = 1

    while open_heap:
        _, _, current = heapq.heappop(open_heap)
        if current == GOAL:
            return reconstruct(came_from, action_from, current)

        if current in closed:
            continue
        closed.add(current)

        for nbr, action in neighbors(current):
            tentative_g = g[current] + 1
            if tentative_g < g.get(nbr, float('inf')):
                came_from[nbr] = current
                action_from[nbr] = action
                g[nbr] = tentative_g
                f[nbr] = tentative_g + manhattan(nbr)
                heapq.heappush(open_heap, (f[nbr], counter, nbr))
                counter += 1

    return None, None

def pretty_print(state):
    print(f" {state[0]} {state[1]} {state[2]}")
    print(f" {state[3]} {state[4]} {state[5]}")
    print(f" {state[6]} {state[7]} {state[8]}")

# ----------------- example -----------------
if __name__ == "__main__":
    # Example start state (solvable)
    start = (1, 2, 3,
             4, 0, 6,
             7, 5, 8)

    path, actions = a_star(start)

    if path is None:
        print("No solution found (or unsolvable).")
    else:
        print("Moves:", len(actions))
        for i, state in enumerate(path):
            print(f"\nStep {i}:")
            pretty_print(state)
            if i < len(actions):
                print("Action ->", actions[i])
