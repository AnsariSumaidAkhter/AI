
# A7: Local Beam Search for TSP

cities = ['A', 'B', 'C', 'D']

distance = {
    ('A','B'): 10, ('A','C'): 15, ('A','D'): 20,
    ('B','C'): 35, ('B','D'): 25, ('C','D'): 30
}

def cost(route):
    total = 0

    for i in range(len(route)):
        a = route[i]
        b = route[(i+1) % len(route)]

        total += distance.get((a,b),
                              distance.get((b,a)))

    return total


beam = [['A', 'B'], ['A', 'C']]
k = 2

for step in range(2):

    candidates = []

    for route in beam:

        for city in cities:

            if city not in route:
                new = route + [city]
                candidates.append(new)

    candidates.sort(key=lambda x: sum(
        distance.get((x[i],x[i+1]),
        distance.get((x[i+1],x[i])))
        for i in range(len(x)-1)))

    beam = candidates[:k]


best = min(beam, key=cost)

print("Best Route:", best + ['A'])
print("Total Distance:", cost(best))
