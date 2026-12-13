
# A1: Simple Reflex Vacuum Cleaner Agent

room = {
    'A': 'Dirty',
    'B': 'Dirty'
}

location = 'A'

while 'Dirty' in room.values():

    print("Current Location:", location)

    if room[location] == 'Dirty':
        print("Action: Suck")
        room[location] = 'Clean'

    else:
        print("Action: Move")
        if location == 'A':
            location = 'B'
        else:
            location = 'A'

print("\nFinal Room Status:", room)
print("Both rooms are clean!")
