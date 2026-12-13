
# B1: BFS Robot Path Planning

from collections import deque

grid = [
    ['S', '.', '.', '#'],
    ['.', '#', '.', '.'],
    ['.', '.', '.', 'G']
]

queue = deque([((0,0), [(0,0)])])
visited = {(0,0)}

while queue:

    (r,c), path = queue.popleft()

    if grid[r][c] == 'G':
        print("Path:", path)
        break

    for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:

        nr = r + dr
        nc = c + dc

        if 0 <= nr < 3 and 0 <= nc < 4:

            if grid[nr][nc] != '#' and (nr,nc) not in visited:

                visited.add((nr,nc))
                queue.append(((nr,nc), path+[(nr,nc)]))
