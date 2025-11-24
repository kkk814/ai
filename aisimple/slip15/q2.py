import math

def alpha_beta(depth, node_index, is_max, scores, height, alpha, beta, counter):
    """
    depth: current depth
    node_index: index into scores (for leaves)
    is_max: True if MAX to play, False for MIN
    scores: list of leaf values
    height: tree height (leaf depth)
    alpha, beta: current bounds
    counter: dict used to count nodes visited
    """
    # count this node visit
    counter['nodes'] += 1

    # base case: leaf node
    if depth == height:
        return scores[node_index]

    if is_max:
        value = -math.inf
        # two children in a full binary tree
        for i in (0, 1):
            child_index = node_index * 2 + i
            v = alpha_beta(depth + 1, child_index, False, scores, height, alpha, beta, counter)
            value = max(value, v)
            alpha = max(alpha, value)
            if alpha >= beta:          # prune
                break
        return value
    else:
        value = math.inf
        for i in (0, 1):
            child_index = node_index * 2 + i
            v = alpha_beta(depth + 1, child_index, True, scores, height, alpha, beta, counter)
            value = min(value, v)
            beta = min(beta, value)
            if alpha >= beta:          # prune
                break
        return value

# Wrapper to call alpha-beta and return nodes visited as well
def run_alpha_beta(scores, height):
    counter = {'nodes': 0}
    best = alpha_beta(0, 0, True, scores, height, -math.inf, math.inf, counter)
    return best, counter['nodes']


# Example usage
if __name__ == "__main__":
    # Leaf values for a full binary tree of height 3 (8 leaves)
    scores = [3, 5, 6, 9, 1, 2, 0, -1]
    height = 3

    best_value, nodes_visited = run_alpha_beta(scores, height)
    print("Best value (MAX):", best_value)
    print("Nodes visited with alpha-beta:", nodes_visited)
