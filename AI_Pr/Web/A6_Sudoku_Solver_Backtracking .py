grid = [
    [1, 0, 0, 4],
    [0, 4, 1, 0],
    [0, 1, 4, 0],
    [4, 0, 0, 1]
]

def solve():
    for r in range(4):
        for c in range(4):
            if grid[r][c] == 0:
                for n in range(1, 5):
                    box_r, box_c = (r // 2) * 2, (c // 2) * 2
                    box = [
                        grid[i][j]
                        for i in range(box_r, box_r + 2)
                        for j in range(box_c, box_c + 2)
                    ]

                    if (n not in grid[r]
                        and all(grid[i][c] != n for i in range(4))
                        and n not in box):
                        grid[r][c] = n
                        if solve():
                            return True
                        grid[r][c] = 0
                return False
    return True

if solve():
    for row in grid:
        print(row)
else:
    print("No solution")