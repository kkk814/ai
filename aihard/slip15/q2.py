def alpha_beta_pruning(node_index, depth, alpha, beta, is_maximizing_player, tree_values):
    """
    Implements the Alpha-Beta Pruning algorithm.

    :param node_index: The index of the current node in the tree_values list.
    :param depth: The current depth in the tree.
    :param alpha: The best value for the Maximizer.
    :param beta: The best value for the Minimizer.
    :param is_maximizing_player: Boolean to check if it's the Maximizer's turn.
    :param tree_values: A list representing the terminal node values of the game tree.
    :return: The optimal value for the current node.
    """
    
    # Base Case: If we have reached a terminal node (leaf), return its value.
    # We check this by seeing if the depth is at the level of the scores.
    # In a perfect binary tree, depth 3 means 2^3=8 leaves.
    if depth == 3:
        return tree_values[node_index]

    # --- Recursive Step ---
    if is_maximizing_player:
        best_value = -float('inf')
        # Explore children nodes (in a binary tree, children are at 2*index and 2*index+1)
        for i in range(2):
            # The node index for children is calculated this way for a simple binary tree structure
            child_node_index = node_index * 2 + i
            value = alpha_beta_pruning(child_node_index, depth + 1, alpha, beta, False, tree_values)
            best_value = max(best_value, value)
            alpha = max(alpha, best_value)
            
            # --- The Pruning Condition ---
            if beta <= alpha:
                print(f"  -> Pruning at Maximizer level (depth {depth}). Alpha: {alpha}, Beta: {beta}")
                break # Prune the remaining children of this node
        return best_value
    else: # Minimizing player's turn
        best_value = float('inf')
        # Explore children nodes
        for i in range(2):
            child_node_index = node_index * 2 + i
            value = alpha_beta_pruning(child_node_index, depth + 1, alpha, beta, True, tree_values)
            best_value = min(best_value, value)
            beta = min(beta, best_value)
            
            # --- The Pruning Condition ---
            if beta <= alpha:
                print(f"  -> Pruning at Minimizer level (depth {depth}). Alpha: {alpha}, Beta: {beta}")
                break # Prune the remaining children of this node
        return best_value

# --- Main Program ---
if __name__ == "__main__":
    # A sample game tree with terminal node scores.
    # This represents the leaves of a tree of depth 3.
    #       (root)
    #      /      \
    #     A        B
    #    / \      / \
    #   C   D    E   F
    #  /\  /\   /\  /\
    # [3, 5, 6, 9, 1, 2, 0, -1]  <- Terminal Scores
    terminal_scores = [3, 5, 6, 9, 1, 2, 0, -1]
    
    print("--- Running Alpha-Beta Pruning ---")
    print(f"Game tree terminal scores: {terminal_scores}\n")
    
    # Start the algorithm from the root node (index 0, depth 0)
    # The first turn is for the Maximizer.
    optimal_value = alpha_beta_pruning(0, 0, -float('inf'), float('inf'), True, terminal_scores)
    
    print("\n-------------------------------------")
    print(f"The optimal value for the Maximizer is: {optimal_value}")
    print("-------------------------------------")