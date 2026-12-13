def vacuum(location, status):
    if status == "Dirty":
        return "Clean"
    elif location == "A":
        return "Move Right"
    else:
        return "Move Left"

print(vacuum("A", "Dirty"))
print(vacuum("B", "Clean"))