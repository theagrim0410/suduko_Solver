import tkinter as tk
from tkinter import messagebox
from sudoku_solver import solveSudoku

def create(msg, i):
    if i == 1 :
        Lable = tk.Label(text=msg, fg="green", font=("Arial", 14))
    else:
        Lable = tk.Label(text=msg, fg="red", font=("Arial", 14))
    Lable.pack()


def delete():
    for widget in tk._default_root.winfo_children():
        if isinstance(widget, tk.Label):
            widget.destroy()
 
def get_board(entries):
    board = []
    for i in range(9):
        row = []
        for j in range(9):
            val = entries[i][j].get().strip()
            if val == "":
                row.append(".")
            elif val.isdigit() and 1 <= int(val) <= 9:
                row.append(val)
            else:
                create("Invalid input! Please enter numbers between 1-9.",0)
                return None
            
        board.append(row)
    return board

def fill_board(entries, board):
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)
            entries[i][j].insert(0, board[i][j])
            entries[i][j].config(fg="green")   

def solve(entries):
    board = get_board(entries)
    if board is None:
        create("Invalid input! Please enter numbers between 1-9.",0)
        return
    if solveSudoku(board):
        fill_board(entries, board)
        create("Sudoku solved successfully!",1)
    else:
        create("Oops ! No solution exists for the given Sudoku",0)

def clear(entries):
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)
            entries[i][j].config(fg="black")  
    delete()
    
def main():
    root = tk.Tk()
    root.title("Sudoku Solver")

    root.configure(bg="#222831") 

    frame = tk.Frame(root, bg="#222831")
    frame.pack(pady=20)

    entries = [[None for _ in range(9)] for _ in range(9)]

    for i in range(9):
        for j in range(9):
            if (i // 3 + j // 3) % 2 == 0:
                bg_color = "#FF0000"
            else:
                bg_color = "#DDDDDD"

            entry = tk.Entry(
                frame, width=3, justify='center',
                font=("Calibri", 20, "bold"),
                bg=bg_color,
                relief=tk.RIDGE,
                bd=3
            )
            entry.grid(row=i, column=j, padx=2, pady=2)
            entries[i][j] = entry

    button_frame = tk.Frame(root, bg="#222831")
    button_frame.pack(pady=15)

    solve_button = tk.Button(button_frame, text="Solve", font=("Arial", 16, "bold"),
                             width=10, bg="#00ADB5", fg="white",
                             command=lambda: solve(entries))
    solve_button.grid(row=0, column=0, padx=15)

    clear_button = tk.Button(button_frame, text="Clear", font=("Arial", 16, "bold"),
                             width=10, bg="#FF5722", fg="white",
                             command=lambda: clear(entries))
    clear_button.grid(row=0, column=1, padx=15)

    root.mainloop()

if __name__ == "__main__":
    main()
