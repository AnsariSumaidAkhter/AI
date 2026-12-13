
# A4: Alpha Beta Pruning

def minimax(depth, node, maximizing, alpha, beta):

    if depth == 2:
        return tree[node]

    if maximizing:
        best = -999

        for i in range(2):
            value = minimax(depth+1, node*2+i,
                            False, alpha, beta)

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = 999

        for i in range(2):
            value = minimax(depth+1, node*2+i,
                            True, alpha, beta)

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


tree = [3, 5, 6, 9]

result = minimax(0, 0, True, -999, 999)

print("Optimal Value:", result)
