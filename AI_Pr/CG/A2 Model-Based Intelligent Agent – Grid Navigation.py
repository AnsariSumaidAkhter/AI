
# A2: Model Based Agent

grid = [
    ['S', '.', '#', '.'],
    ['.', '.', '#', '.'],
    ['#', '.', '.', '.'],
    ['.', '.', '.', 'G']
]

start = (0, 0)
goal = (3, 3)

visited = set()
queue = [(start, [start])]

while queue:
    position, path = queue.pop(0)
    r, c = position

    if position == goal:
        print("Path:", path)
        break

    if position in visited:
        continue

    visited.add(position)

    for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
        nr, nc = r + dr, c + dc

        if 0 <= nr < 4 and 0 <= nc < 4:
            if grid[nr][nc] != '#' and (nr,nc) not in visited:
                queue.append(((nr,nc), path + [(nr,nc)]))

print("Internal State:", visited)
