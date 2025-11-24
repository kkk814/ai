PLAYER = 'X'
AI = 'O'

def print_board(board):
    """Prints the Tic-Tac-Toe board."""
    print("\n")
    for row in board:
        print(f" {' | '.join(row)} ")
        print("---|---|---")

def is_winner(board, player):
    """Checks if the specified player has won."""
    # Check rows, columns, and diagonals
    win_conditions = [
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]],
    ]
    return [player, player, player] in win_conditions

def is_board_full(board):
    """Checks if the board is full (a draw)."""
    for row in board:
        if ' ' in row:
            return False
    return True

def get_empty_cells(board):
    """Returns a list of all empty cells."""
    cells = []
    for r in range(3):
        for c in range(3):
            if board[r][c] == ' ':
                cells.append((r, c))
    return cells

# --- Minimax Algorithm ---

def minimax(board, depth, is_maximizing):
    """
    The core minimax recursive function.
    :param board: The current state of the board.
    :param depth: The depth of the recursion tree.
    :param is_maximizing: True if it's the AI's turn (Maximizer), False for Player's turn (Minimizer).
    :return: The best score for the current player.
    """
    
    # --- Base Cases: Check for terminal states (win, lose, draw) ---
    if is_winner(board, AI):
        return 10 - depth  # AI wins, score is positive
    if is_winner(board, PLAYER):
        return depth - 10  # Player wins, score is negative
    if is_board_full(board):
        return 0  # It's a draw

    # --- Recursive Step ---
    if is_maximizing: # AI's turn (Maximizer)
        best_score = -float('inf')
        for r, c in get_empty_cells(board):
            board[r][c] = AI
            score = minimax(board, depth + 1, False)
            board[r][c] = ' ' # Undo the move
            best_score = max(score, best_score)
        return best_score
    else: # Player's turn (Minimizer)
        best_score = float('inf')
        for r, c in get_empty_cells(board):
            board[r][c] = PLAYER
            score = minimax(board, depth + 1, True)
            board[r][c] = ' ' # Undo the move
            best_score = min(score, best_score)
        return best_score

def find_best_move(board):
    """
    Finds the best possible move for the AI.
    It loops through all empty cells, calls minimax for each,
    and returns the move that gives the highest score.
    """
    best_score = -float('inf')
    best_move = None
    
    for r, c in get_empty_cells(board):
        board[r][c] = AI
        score = minimax(board, 0, False) # Start minimax for the Minimizer's turn
        board[r][c] = ' ' # Undo the move
        
        if score > best_score:
            best_score = score
            best_move = (r, c)
            
    return best_move

# --- Main Game Loop ---
if __name__ == "__main__":
    board = [[' ' for _ in range(3)] for _ in range(3)]
    
    while True:
        print_board(board)
        
        # --- Player's Turn ---
        if not is_board_full(board):
            try:
                row, col = map(int, input("Enter your move (row col): ").split())
                if board[row][col] == ' ':
                    board[row][col] = PLAYER
                else:
                    print("Cell is already taken!")
                    continue
            except (ValueError, IndexError):
                print("Invalid input! Please enter row and column as two numbers (e.g., 0 1).")
                continue
        else:
            print("It's a draw!")
            break

        if is_winner(board, PLAYER):
            print_board(board)
            print("Congratulations! You win!")
            break
        
        # --- AI's Turn ---
        if not is_board_full(board):
            ai_move = find_best_move(board)
            if ai_move:
                board[ai_move[0]][ai_move[1]] = AI
                print(f"AI plays move: {ai_move[0]} {ai_move[1]}")
        else:
            print_board(board)
            print("It's a draw!")
            break

        if is_winner(board, AI):
            print_board(board)
            print("AI wins! Better luck next time.")
            break