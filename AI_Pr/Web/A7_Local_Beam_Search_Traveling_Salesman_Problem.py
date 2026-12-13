from itertools import permutations

dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

def cost(path):
    return sum(dist[path[i]][path[i + 1]]
               for i in range(len(path) - 1)) + dist[path[-1]][path[0]]

beam = [(0,) + p for p in permutations([1, 2, 3])]
beam = sorted(beam, key=cost)[:2]

for _ in range(5):
    candidates = []
    for path in beam:
        candidates.extend((0,) + p for p in permutations(path[1:]))
    beam = sorted(set(candidates), key=cost)[:2]

print("Best path:", beam[0] + (0,))
print("Distance:", cost(beam[0]))