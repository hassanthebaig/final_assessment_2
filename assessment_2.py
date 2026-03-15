import tkinter as tk
from tkinter import messagebox

# create window
root = tk.Tk()
root.title("Tic Tac Toe")

current_player = "X"
board = [""] * 9
buttons = []

def check_winner():
    win_combos = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]

    for a,b,c in win_combos:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None


def click(i):
    global current_player

    if board[i] == "":
        board[i] = current_player
        buttons[i]["text"] = current_player

        winner = check_winner()

        if winner:
            if winner == "Draw":
                messagebox.showinfo("Game Over", "It's a draw!")
            else:
                messagebox.showinfo("Game Over", f"Player {winner} wins!")
            reset_board()
            return

        current_player = "O" if current_player == "X" else "X"


def reset_board():
    global board, current_player
    board = [""] * 9
    current_player = "X"
    for b in buttons:
        b["text"] = ""


# create buttons
for i in range(9):
    button = tk.Button(root, text="", font=("Arial", 30), width=5, height=2,
                       command=lambda i=i: click(i))
    button.grid(row=i//3, column=i%3)
    buttons.append(button)

root.mainloop()
