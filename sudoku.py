#sudoku solver app

from tkinter import *
from tkinter import messagebox

import time
start_time = None
running = False

#  Sudoku Puzzles 
PUZZLES = {
    "Easy": '''530070000
600195000
098000060
800060003
400803001
700020006
060000280
000419005
000080079''',

    "Medium": '''200080300
060070084
030500209
000105408
000000000
402706000
301007040
720040060
004010003''',

    "Hard": '''000000907
000420180
000705026
100904000
050000040
000507009
920108000
034059000
507000000'''
}

#puzzle display 
def get_puzzle(level):
    """Convert puzzle string into 2D list"""
    board = []
    for row in PUZZLES[level].split("\n"):
        board.append([int(ch) for ch in row])
    return board

#Find an empty cell (row, col)
def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None
#Check if placing num at pos is valid
def valid_num(board, num, pos):
    
    r, c = pos

    # Row
    if num in board[r]:
        return False

    # Column
    if num in [board[i][c] for i in range(9)]:
        return False

    # 3x3 Box
    row_box, col_box = (r // 3) * 3, (c // 3) * 3
    for i in range(row_box, row_box + 3):
        for j in range(col_box, col_box + 3):
            if board[i][j] == num:
                return False

    return True
# Backtracking solver 
def solve(board):
   
    empty = find_empty(board)
    if not empty:
        return True
    r, c = empty

    for num in range(1, 10):
        if valid_num(board, num, (r, c)):
            board[r][c] = num
            if solve(board):
                return True
            board[r][c] = 0
    return False

# GUI functions
cells = [[None for _ in range(9)] for _ in range(9)]
current_puzzle = None
current_level= "Easy"

def draw_board(puzzle):
    """Draw Sudoku grid with 3x3 box spacing"""
    for r in range(9):
        for c in range(9):
            val = puzzle[r][c]

            padx = (5, 2) if c % 3 == 0 else 2
            pady = (5, 2) if r % 3 == 0 else 2

            entry = Entry(root, width=2, font=("Arial", 18), justify="center")

            if val != 0:
                entry.insert(0, str(val))
                entry.config(state="disabled", disabledforeground="black")

            entry.grid(row=r+3,column=c,padx=padx, pady=pady)
            cells[r][c] = entry
#Read numbers from grid into 2D list
def get_board_from_gui():
    
    board = []
    for r in range(9):
        row = []
        for c in range(9):
            val = cells[r][c].get()
            row.append(int(val) if val.isdigit() else 0)
        board.append(row)
    return board

#Mark invalid entries red
def highlight_errors():
    
    board = get_board_from_gui()
    errors = False
    for r in range(9):
        for c in range(9):
            val = cells[r][c].get()
            if val.isdigit():
                num = int(val)
                board[r][c] = 0  # clear temporarily
                if not valid_num(board, num, (r, c)):
                    cells[r][c].config(fg="red")
                    errors = True
                else:
                    cells[r][c].config(fg="black")
                board[r][c] = num
    return errors

# Button Commands 
# Solve puzzle from GUI
def solve_gui():
    stop_timer()
    board = get_board_from_gui()
    if highlight_errors():
        messagebox.showerror("Invalid Input", "Fix the red cells first.")
        return
    if solve(board):
        for r in range(9):
            for c in range(9):
                cells[r][c].config(state=NORMAL, fg="black")
                cells[r][c].delete(0, END)
                cells[r][c].insert(0, str(board[r][c]))
    else:
        messagebox.showerror("Error", "No solution exists!")

def reset_board():
    """Reset to original puzzle"""
    global current_puzzle
    stop_timer()
    for r in range(9):
        for c in range(9):
            cells[r][c].config(state=NORMAL, fg="black")
            cells[r][c].delete(0, END)
            val = current_puzzle[r][c]
            if val != 0:
                cells[r][c].insert(0, str(val))
                cells[r][c].config(state="disabled", disabledforeground="black")

def load_level(level):
    """Load puzzle of given difficulty"""
    global current_level
    current_level = level
    reset_board()
    
#start,update and stop timer
def start_game():
    global current_puzzle, start_time, running
    current_puzzle = get_puzzle(current_level)
    reset_board()
    start_time = time.time()
    running = True
    update_timer()

def stop_timer():
    """Stop the game timer"""
    global running
    running = False

def update_timer():
    if running:
        elapsed = int(time.time() - start_time)
        mins, secs = divmod(elapsed, 60)
        timer_label.config(text=f"⏱️ Time: {mins:02}:{secs:02}")
        root.after(1000, update_timer)
  
# Tkinter Setup 
root = Tk()
root.title("Sudoku Solver")
root.geometry("500x600")

Label(root, text="Sudoku Solver", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=11, pady=10)

Label(root, text="Choose Difficulty:", font=("Arial", 11, "bold")).grid(row=1, column=0,columnspan=11)
Button(root, text="Easy", command=lambda: load_level("Easy")).grid(row=2, column=4)
Button(root, text="Medium", command=lambda: load_level("Medium")).grid(row=2, column=5, columnspan=2)
Button(root, text="Hard", command=lambda: load_level("Hard")).grid(row=2, column=7)

timer_label = Label(root, text="⏱️ Time: 00:00", font=("Arial", 12))
timer_label.grid(row=0, column=9, columnspan=3, pady=10)

# Initial board
current_puzzle = get_puzzle("Easy")
draw_board(current_puzzle)

Button(root, text="Play", font=("Arial", 12), command=start_game,bg="blue", fg="white").grid(row=13, column=0, columnspan=2, pady=10)
Button(root,text="Solve",font=("Arial", 12),command=solve_gui,bg="green",fg="white").grid(row=13, column=2, columnspan=2, pady=20)

Button(root,text="Reset",font=("Arial", 12),command=reset_board,bg="red",fg="white").grid(row=13, column=5, columnspan=2, pady=20)

root.mainloop()

