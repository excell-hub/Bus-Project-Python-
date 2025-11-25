options = ["1: whaat type of ticket would you like:", "2: List all the ticket types"]

welcome = "Hello this is the bus ticketing system, please pick one of the options below by typing in one of the following numbers"
print(welcome)

for option in options:
    print(option)
choice = int(input("Enter your choice by typing in a number: "))

print("you chose", options[choice - 1])
