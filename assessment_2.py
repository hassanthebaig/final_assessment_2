import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")

# change window background to dark blue
root.configure(bg="dark blue")

current_player = "X"
buttons = []

def check_winner():
    win_cond = [(0,1,2), (3,4,5), (6,7,8),
                (0,3,6), (1,4,7), (2,5,8),
                (0,4,8), (2,4,6)]
    for a, b, c in win_cond:
        if buttons[a]["text"] == buttons[b]["text"] == buttons[c]["text"] != "":
            return True
    return False


def restart_game():
    global current_player
    current_player = "X"
    for btn in buttons:
        btn["text"] = ""


def on_click(idx):
    global current_player

    if buttons[idx]["text"] == "":
        buttons[idx]["text"] = current_player

        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            restart_game()

        elif all(btn["text"] != "" for btn in buttons):
            messagebox.showinfo("Game Over", "Its a draw. Try winning the next round.")
            restart_game()

        else:
            current_player = "O" if current_player == "X" else "X"


# Create 3x3 grid
for i in range(9):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 20),
        width=5,
        height=2,
        bg="dark blue",
        fg="white",
        activebackground="blue",
        command=lambda i=i: on_click(i)
    )
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)


# Restart button
restart_btn = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 14),
    bg="blue",
    fg="white",
    command=restart_game
)

restart_btn.grid(row=3, column=0, columnspan=3, pady=10)

root.mainloop()