import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")

# change window background to dark blue
root.configure(bg="dark blue")

current_player = "X"
buttons = []

def check_winner():
    # Winning combinations
    win_cond = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for a, b, c in win_cond:
        if buttons[a]["text"] == buttons[b]["text"] == buttons[c]["text"] != "":
            return True
    return False

def on_click(idx):
    global current_player
    if buttons[idx]["text"] == "":
        buttons[idx]["text"] = current_player
        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            root.destroy()
        elif all(btn["text"] != "" for btn in buttons):
            messagebox.showinfo("Game Over", "Its a draw. Try winning the next round.")
            root.destroy()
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
        bg="dark blue",     # button color
        fg="white",         # text color
        activebackground="blue",
        command=lambda i=i: on_click(i)
    )
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

root.mainloop()