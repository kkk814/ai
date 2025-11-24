from collections import deque

# Possible boat moves: (missionaries, cannibals) moved in one crossing
MOVES = [(2,0),(0,2),(1,0),(0,1),(1,1)]

def valid(state):
    """Return True if state (Ml, Cl, boat) is safe (no bank has cannibals > missionaries)."""
    Ml, Cl, _ = state
    Mr = 3 - Ml
    Cr = 3 - Cl
    # On each bank, missionaries must be 0 or >= cannibals
    if Ml < 0 or Cl < 0 or Ml > 3 or Cl > 3:
        return False
    if Ml > 0 and Ml < Cl:
        return False
    if Mr > 0 and Mr < Cr:
        return False
    return True

def successors(state):
    """Generate (new_state, action_str) from state."""
    Ml, Cl, boat = state
    results = []
    if boat == 0:  # boat on left bank: move people left -> right
        for m,c in MOVES:
            new = (Ml - m, Cl - c, 1)
            action = f"Left -> Right: M{m}, C{c}"
            if valid(new):
                results.append((new, action))
    else:  # boat on right bank: move people right -> left
        for m,c in MOVES:
            new = (Ml + m, Cl + c, 0)
            action = f"Right -> Left: M{m}, C{c}"
            if valid(new):
                results.append((new, action))
    return results

def solve_mc():
    start = (3, 3, 0)   # (missionaries_left, cannibals_left, boat_pos (0=left,1=right))
    goal  = (0, 0, 1)
    q = deque([start])
    parent = {start: None}
    action_taken = {start: None}
    visited = {start}

    while q:
        cur = q.popleft()
        if cur == goal:
            # reconstruct path
            path = []
            actions = []
            s = cur
            while s is not None:
                path.append(s)
                actions.append(action_taken[s])
                s = parent[s]
            path.reverse()
            actions.reverse()
            # drop the first None action
            return path, actions[1:]
        for nxt, act in successors(cur):
            if nxt not in visited:
                visited.add(nxt)
                parent[nxt] = cur
                action_taken[nxt] = act
                q.append(nxt)
    return None, None  # no solution found

if __name__ == "__main__":
    path, actions = solve_mc()
    if path is None:
        print("No solution found.")
    else:
        print(f"Solution in {len(actions)} moves:\n")
        for i, state in enumerate(path):
            Ml, Cl, boat = state
            Mr, Cr = 3 - Ml, 3 - Cl
            side = "Left" if boat == 0 else "Right"
            print(f"Step {i}: Left bank -> M:{Ml} C:{Cl} | Right bank -> M:{Mr} C:{Cr} | Boat: {side}")
            if i < len(actions):
                print("    Action:", actions[i])
        print("\nDone.")
