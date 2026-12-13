
# C1: Medical Expert System

symptoms = input("Enter symptoms (fever,cough): ").lower()

# Forward Chaining

if "fever" in symptoms and "cough" in symptoms:
    result = "Possible Flu"
else:
    result = "No matching rule"

print("Forward Chaining:", result)


# Backward Chaining

query = input("Enter hypothesis (flu): ").lower()

if query == "flu":

    if "fever" in symptoms and "cough" in symptoms:
        print("Backward Chaining: Hypothesis Supported")
    else:
        print("Backward Chaining: Hypothesis Not Supported")

else:
    print("No rule available")


print("Educational demonstration only.")
