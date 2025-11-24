def print_board(b):
    print()
    print(f" {b[0]} | {b[1]} | {b[2]} ")
    print("---+---+---")
    print(f" {b[3]} | {b[4]} | {b[5]} ")
    print("---+---+---")
    print(f" {b[6]} | {b[7]} | {b[8]} ")
    print()

def check_winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for i,j,k in wins:
        if b[i] == b[j] == b[k] and b[i] != ' ':
            return b[i]
    return 'Draw' if all(x != ' ' for x in b) else None

def play():
    board = [' '] * 9
    player = 'X'
    print("Tic-Tac-Toe (positions 1..9). X starts.")
    print_board(board)
    while True:
        try:
            pos = int(input(f"Player {player}, choose position (1-9): ")) - 1
        except ValueError:
            print("Enter a number 1-9.")
            continue
        if pos < 0 or pos > 8 or board[pos] != ' ':
            print("Invalid move. Try again.")
            continue
        board[pos] = player
        print_board(board)
        result = check_winner(board)
        if result:
            if result == 'Draw':
                print("It's a draw!")
            else:
                print(f"Player {result} wins!")
            break
        player = 'O' if player == 'X' else 'X'

if __name__ == "__main__":
    play()
