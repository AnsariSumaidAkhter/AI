def winner(b):
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, c, d in lines:
        if b[a] == b[c] == b[d] != "-":
            return b[a]
    return None

def minimax(b, player):
    w = winner(b)

    if w == "X":
        return 1
    if w == "O":
        return -1
    if "-" not in b:
        return 0

    scores = []
    for i in range(9):
        if b[i] == "-":
            b[i] = player
            next_player = "O" if player == "X" else "X"
            scores.append(minimax(b, next_player))
            b[i] = "-"

    return max(scores) if player == "X" else min(scores)

board = ["-"] * 9
best_move = -1
best_score = -100

for i in range(9):
    board[i] = "X"
    score = minimax(board, "O")
    board[i] = "-"

    if score > best_score:
        best_score = score
        best_move = i

board[best_move] = "X"
print("Best move:", best_move)
print("Board:", board)