
# B7: Minimax Algorithm

def minimax(depth, isMax):

    if depth == 3:
        return 0

    if isMax:
        best = -999

        for value in [3, 5]:
            score = minimax(depth+1, False)
            best = max(best, score + value)

        return best

    else:
        best = 999

        for value in [2, 4]:
            score = minimax(depth+1, True)
            best = min(best, score - value)

        return best


result = minimax(0, True)

print("Optimal Value:", result)
