grid = [
    ['S', '.', '#'],
    ['.', '#', '.'],
    ['.', '.', 'G']
]
visited = set()

def move(r, c):
    if (r, c) in visited:
        return False
    if r < 0 or c < 0 or r >= 3 or c >= 3:
        return False
    if grid[r][c] == '#':
        return False

    visited.add((r, c))
    print("Visit:", r, c)

    if grid[r][c] == 'G':
        print("Goal reached!")
        return True

    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        if move(r + dr, c + dc):
            return True
    return False

move(0, 0)