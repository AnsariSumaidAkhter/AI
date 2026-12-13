import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def h(s):
    return sum(s[i] != goal[i] and s[i] != 0
               for i in range(9))

pq = [(h(start), 0, start, [])]
visited = set()

while pq:
    f, g, s, path = heapq.heappop(pq)

    if s == goal:
        print("Solution:", path + [s])
        break

    if s in visited:
        continue
    visited.add(s)

    z = s.index(0)
    r, c = divmod(z, 3)

    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            nz = nr * 3 + nc
            t = list(s)
            t[z], t[nz] = t[nz], t[z]
            t = tuple(t)

            if t not in visited:
                heapq.heappush(
                    pq, (g + 1 + h(t), g + 1, t, path + [s])
                )