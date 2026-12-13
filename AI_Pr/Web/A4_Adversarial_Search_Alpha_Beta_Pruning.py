def alphabeta(depth, node, maximizing, values, alpha, beta):
    if depth == 2:
        return values[node]

    if maximizing:
        best = -float('inf')
        for i in range(2):
            best = max(best, alphabeta(
                depth + 1, node * 2 + i, False,
                values, alpha, beta))
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best

    best = float('inf')
    for i in range(2):
        best = min(best, alphabeta(
            depth + 1, node * 2 + i, True,
            values, alpha, beta))
        beta = min(beta, best)
        if beta <= alpha:
            break
    return best

values = [3, 5, 6, 9]
print("Best value:", alphabeta(
    0, 0, True, values, -float('inf'), float('inf')))