user_input = input("Enter a number: ")
try:
    number = int(user_input)
    print(f"You entered the number: {number}")
except ValueError:
    print("That's not a valid number. Please enter an integer.")

