
# A3: A* Search for 8 Puzzle

import heapq

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def heuristic(state):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1
    return count

pq = [(heuristic(start), 0, start)]
visited = set()

while pq:
    f, g, state = heapq.heappop(pq)

    if state in visited:
        continue

    visited.add(state)

    if state == goal:
        print("Goal Reached!")
        print(state)
        break

    zero = state.index(0)

    for move in [-3, 3, -1, 1]:
        new = zero + move

        if 0 <= new < 9:
            if abs(zero // 3 - new // 3) + abs(zero % 3 - new % 3) == 1:
                temp = list(state)
                temp[zero], temp[new] = temp[new], temp[zero]
                new_state = tuple(temp)

                if new_state not in visited:
                    new_g = g + 1
                    new_f = new_g + heuristic(new_state)
                    heapq.heappush(pq, (new_f, new_g, new_state))
