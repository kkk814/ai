def print_board(board):
    """
    This function prints the Tic-Tac-Toe board in a readable format.
    
    :param board: A 3x3 list of lists representing the game board.
    """
    print("\n   TIC-TAC-TOE")
    print("-------------------")
    for i, row in enumerate(board):
        # Print each row with separators
        print(f"{i} | {' | '.join(row)} |")
        if i < 2:
            print("  |---|---|---|")
    print("-------------------")
    print("    0   1   2  ") # Column numbers for user reference

def check_win(board, player):
    """
    Checks if the specified player has won the game.
    
    :param board: The 3x3 game board.
    :param player: The player to check for a win ('X' or 'O').
    :return: True if the player has won, False otherwise.
    """
    # Check rows for a win
    for row in board:
        if all(cell == player for cell in row):
            return True
            
    # Check columns for a win
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
            
    # Check diagonals for a win
    # Top-left to bottom-right
    if all(board[i][i] == player for i in range(3)):
        return True
    # Top-right to bottom-left
    if all(board[i][2-i] == player for i in range(3)):
        return True
        
    # If no win condition is met
    return False

def check_draw(board):
    """
    Checks if the game is a draw (i.e., the board is full).
    
    :param board: The 3x3 game board.
    :return: True if the game is a draw, False otherwise.
    """
    # If any cell is still empty, it's not a draw
    for row in board:
        if ' ' in row:
            return False
    # If all cells are filled, it's a draw
    return True

def tic_tac_toe_game():
    """
    Main function to run the Tic-Tac-Toe game.
    """
    # Initialize a 3x3 board with empty spaces
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'
    
    # Main game loop
    while True:
        print_board(board)
        print(f"Player '{current_player}', it's your turn.")
        
        try:
            # --- Get and validate player input ---
            row = int(input("Enter the row number (0, 1, or 2): "))
            col = int(input("Enter the column number (0, 1, or 2): "))
            
            # Check if the chosen cell is valid and empty
            if row in [0, 1, 2] and col in [0, 1, 2] and board[row][col] == ' ':
                # Place the player's mark on the board
                board[row][col] = current_player
                
                # --- Check for game over conditions ---
                # Check for a win
                if check_win(board, current_player):
                    print_board(board)
                    print(f"\nCongratulations! Player '{current_player}' wins! ")
                    break # Exit the loop
                    
                # Check for a draw
                if check_draw(board):
                    print_board(board)
                    print("\nThe game is a draw! ")
                    break # Exit the loop
                    
                # --- Switch to the other player ---
                current_player = 'O' if current_player == 'X' else 'X'
                
            else:
                print("\nInvalid move. That spot is already taken or out of bounds. Please try again.")
        
        except ValueError:
            print("\nInvalid input. Please enter numbers only (0, 1, or 2).")

# --- Start the game ---
if __name__ == "__main__":
    tic_tac_toe_game()