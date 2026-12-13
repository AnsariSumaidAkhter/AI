def water_jug():
    stack = [(0, 0)]
    visited = set()

    while stack:
        a, b = stack.pop()

        if (a, b) in visited:
            continue
        visited.add((a, b))
        print(a, b)

        if a == 2 or b == 2:
            print("Goal reached")
            return

        stack.extend([
            (4, b), (a, 3), (0, b), (a, 0),
            (a - min(a, 3 - b), b + min(a, 3 - b)),
            (a + min(b, 4 - a), b - min(b, 4 - a))
        ])

water_jug()