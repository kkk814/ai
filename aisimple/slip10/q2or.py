def minimax(depth, node_index, is_max, scores, height):
    """
    depth: current depth
    node_index: index in scores list
    is_max: True for MAX player, False for MIN player
    scores: leaf scores (list)
    height: maximum depth
    """

    # If leaf node reached → return its value
    if depth == height:
        return scores[node_index]

    # If MAX player's turn
    if is_max:
        left = minimax(depth + 1, node_index * 2, False, scores, height)
        right = minimax(depth + 1, node_index * 2 + 1, False, scores, height)
        return max(left, right)

    # If MIN player's turn
    else:
        left = minimax(depth + 1, node_index * 2, True, scores, height)
        right = minimax(depth + 1, node_index * 2 + 1, True, scores, height)
        return min(left, right)


# Example game tree with 8 leaf nodes (height = 3)
scores = [3, 5, 6, 9, 1, 2, 0, -1]

# Height = log2(total leaves) = log2(8) = 3
height = 3

best_value = minimax(0, 0, True, scores, height)
print("Best value:", best_value)
