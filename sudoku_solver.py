row = [0] * 9
col = [0] * 9
square = [0] * 9

def check(i, j, ch):
    no = int(ch)
    pos = 1 << (no - 1)
    if row[i] & pos: return False
    if col[j] & pos: return False
    ind = (i // 3) * 3 + (j // 3)
    if square[ind] & pos: return False
    return True

def place(i, j, ch):
    no = int(ch)
    pos = 1 << (no - 1)
    row[i] |= pos
    col[j] |= pos
    ind = (i // 3) * 3 + (j // 3)
    square[ind] |= pos

def remove(i, j, ch):
    no = int(ch)
    pos = ~(1 << (no - 1))
    row[i] &= pos
    col[j] &= pos
    ind = (i // 3) * 3 + (j // 3)
    square[ind] &= pos

def preprocess(board):
    for i in range(9):
        for j in range(9):
            ch = board[i][j]
            if ch == "." or ch == "":  # empty cell is valid
                continue
            try:
                no = int(ch)
            except ValueError:
                return False
            pos = 1 << (no - 1)
            ind = (i // 3) * 3 + (j // 3)
            if (row[i] & pos) or (col[j] & pos) or (square[ind] & pos):
                return False
            row[i] |= pos
            col[j] |= pos
            square[ind] |= pos
    return True

def solve(board, i=0, j=0):
    if i == 8 and j == 9:
        return True
    if j == 9:
        i += 1
        j = 0
    if board[i][j] != "." and board[i][j] != "":
        return solve(board, i, j + 1)
    for num in range(1, 10):
        ch = str(num)
        if check(i, j, ch):
            board[i][j] = ch
            place(i, j, ch)
            if solve(board, i, j + 1):
                return True
            remove(i, j, ch)
            board[i][j] = "."
    return False

def solveSudoku(board):
    global row, col, square
    row = [0]*9
    col = [0]*9
    square = [0]*9

    for i in range(9):
        for j in range(9):
            if board[i][j] == "":
                board[i][j] = "."

    if not preprocess(board):
        return False
    return solve(board)
