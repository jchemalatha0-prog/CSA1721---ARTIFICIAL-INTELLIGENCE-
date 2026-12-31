def solve(row, board):
    if row == 8:
        return True

    for col in range(8):
        if all(board[i] != col and abs(board[i]-col) != row-i
               for i in range(row)):
            board[row] = col
            if solve(row+1, board):
                return True
    return False

board = [-1]*8
solve(0, board)

for r in range(8):
    print(" ".join("Q" if board[r] == c else "." for c in range(8)))
