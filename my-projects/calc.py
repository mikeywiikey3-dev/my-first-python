# This is a comment - Python ignores it!
name = input("What is your name? ")
birth_year = input("What year were you born? ")

# We convert input (text) into an integer (number) to do math
age = 2026 - int(birth_year)

print(f"Hey {name}, in 2026 you will be (or are) {age} years old!")

