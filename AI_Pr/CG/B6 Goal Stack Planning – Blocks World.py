
# B6: Blocks World Planning

state = {
    "OnTable(A)",
    "OnTable(B)",
    "Clear(A)",
    "Clear(B)",
    "HandEmpty"
}

print("Initial State:", state)

# Action 1: PICKUP(A)

if "OnTable(A)" in state and "Clear(A)" in state:

    state.remove("OnTable(A)")
    state.remove("Clear(A)")
    state.remove("HandEmpty")

    state.add("Holding(A)")

    print("Action: PICKUP(A)")


# Action 2: STACK(A,B)

if "Holding(A)" in state and "Clear(B)" in state:

    state.remove("Holding(A)")
    state.remove("Clear(B)")

    state.add("On(A,B)")
    state.add("Clear(A)")
    state.add("HandEmpty")

    print("Action: STACK(A,B)")


print("Final State:", state)

if "On(A,B)" in state:
    print("Goal Achieved!")
