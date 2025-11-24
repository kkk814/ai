def print_board(b):
    print()
    print(f" {b[0]} | {b[1]} | {b[2]} ")
    print("---+---+---")
    print(f" {b[3]} | {b[4]} | {b[5]} ")
    print("---+---+---")
    print(f" {b[6]} | {b[7]} | {b[8]} ")
    print()

def check_winner(b):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),  # rows
        (0,3,6),(1,4,7),(2,5,8),  # cols
        (0,4,8),(2,4,6)           # diagonals
    ]
    for (i,j,k) in wins:
        if b[i] == b[j] == b[k] and b[i] in ('X','O'):
            return b[i]
    if all(cell in ('X','O') for cell in b):
        return 'Draw'
    return None

def valid_move(b, pos):
    return 0 <= pos <= 8 and b[pos] == ' '

def play_tic_tac_toe():
    board = [' '] * 9
    current = 'X'  # X always starts
    print("Tic-Tac-Toe: positions are 0..8 left-to-right, top-to-bottom\n")
    print_board(board)

    while True:
        try:
            pos = int(input(f"Player {current}, enter position (0-8): ").strip())
        except ValueError:
            print("Invalid input — enter an integer 0 to 8.")
            continue

        if not valid_move(board, pos):
            print("Invalid move — position taken or out of range. Try again.")
            continue

        board[pos] = current
        print_board(board)

        result = check_winner(board)
        if result:
            if result == 'Draw':
                print("It's a draw!")
            else:
                print(f"Player {result} wins!")
            break

        # switch player
        current = 'O' if current == 'X' else 'X'

if __name__ == "__main__":
    play_tic_tac_toe()
