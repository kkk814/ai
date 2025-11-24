def minimax(depth, node_index, is_max, scores, height):
    # Base condition: leaf node reached
    if depth == height:
        return scores[node_index]

    if is_max:
        # MAX player's turn → choose max
        return max(
            minimax(depth + 1, node_index * 2, False, scores, height),
            minimax(depth + 1, node_index * 2 + 1, False, scores, height)
        )
    else:
        # MIN player's turn → choose min
        return min(
            minimax(depth + 1, node_index * 2, True, scores, height),
            minimax(depth + 1, node_index * 2 + 1, True, scores, height)
        )


# Example leaf node values (small game tree)
scores = [3, 5, 6, 9, 1, 2, 0, -1]

# Tree height = log2(8) = 3
height = 3

best_value = minimax(0, 0, True, scores, height)
print("Best value:", best_value)
