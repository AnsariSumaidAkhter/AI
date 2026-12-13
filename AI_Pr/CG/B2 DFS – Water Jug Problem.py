
# B2: DFS Water Jug

stack = [(0, 0)]
visited = set()

capacity1 = 4
capacity2 = 3
target = 2

while stack:

    a, b = stack.pop()

    if (a,b) in visited:
        continue

    visited.add((a,b))

    print(a,b)

    if a == target or b == target:
        print("Goal Reached!")
        break

    pour1 = min(a, capacity2-b)
    pour2 = min(b, capacity1-a)

    states = [
        (capacity1,b),
        (a,capacity2),
        (0,b),
        (a,0),
        (a-pour1,b+pour1),
        (a+pour2,b-pour2)
    ]

    for state in states:
        if state not in visited:
            stack.append(state)
