
# C2: Movie Recommendation System

genre = input("Enter genre (action/comedy/science): ").lower()

if genre == "action":
    print("Recommended Movie: Mission Impossible")

elif genre == "comedy":
    print("Recommended Movie: The Intern")

elif genre == "science":
    print("Recommended Movie: The Martian")

else:
    print("No recommendation available")
