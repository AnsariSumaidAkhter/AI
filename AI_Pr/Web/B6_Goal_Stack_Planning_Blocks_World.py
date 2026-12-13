blocks = {
    'A': 'Table',
    'B': 'Table',
    'C': 'Table'
}

goals = [('B', 'C'), ('A', 'B')]

for block, target in goals:
    print("Move", block, "onto", target)
    blocks[block] = target

print("Final arrangement:")
print(blocks)