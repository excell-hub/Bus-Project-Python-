options = ["1 what type of ticket would you like:", "option 2 List all the ticket types"]

welcome = "Hello this is the bus ticketing system, please pick one of the options below by typing in one of the following numbers"
print(welcome)

for option in options:
    print(option)
choice = int(input("Enter your choice by typing in a number: "))

if choice == 0:
    print("You chose: Choose a ticket type")
elif choice == 1:
    print("You chose: List the ticket types")
else:
    print("Invalid choice! Please try again.")
