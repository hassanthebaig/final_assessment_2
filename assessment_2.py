# Running full game in console to check for errors
# Tic Tac Toe Game

board = [" "] * 9

def show_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_win(player):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def board_full():
    return " " not in board

player = "X"

while True:
    show_board()

    move = int(input(f"Player {player}, choose position (1-9): ")) - 1

    if board[move] == " ":
        board[move] = player
    else:
        print("Spot already taken!")
        continue

    if check_win(player):
        show_board()
        print(f"🎉 Player {player} wins!")
        break

    if board_full():
        show_board()
        print("It's a draw!")
        break

    player = "O" if player == "X" else "X"