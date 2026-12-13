
# A6: Sudoku Solver

board = [
[5,3,0,0,7,0,0,0,0],
[6,0,0,1,9,5,0,0,0],
[0,9,8,0,0,0,0,6,0],
[8,0,0,0,6,0,0,0,3],
[4,0,0,8,0,3,0,0,1],
[7,0,0,0,2,0,0,0,6],
[0,6,0,0,0,0,2,8,0],
[0,0,0,4,1,9,0,0,5],
[0,0,0,0,8,0,0,7,9]
]

def safe(r, c, n):

    for i in range(9):
        if board[r][i] == n or board[i][c] == n:
            return False

    sr = (r//3)*3
    sc = (c//3)*3

    for i in range(sr, sr+3):
        for j in range(sc, sc+3):
            if board[i][j] == n:
                return False

    return True


def solve():

    for r in range(9):
        for c in range(9):

            if board[r][c] == 0:

                for n in range(1, 10):

                    if safe(r, c, n):
                        board[r][c] = n

                        if solve():
                            return True

                        board[r][c] = 0

                return False

    return True


if solve():
    for row in board:
        print(row)
else:
    print("No solution")
