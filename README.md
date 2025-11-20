# Bus_Ticket_Python_Project
Repository Dedicated to my Bus ticket python project 

USE CASE 1: Display Main Menu
Actor: Any User
Goal: Display all the available ooptions and pick one 

Main Success Scenario: (If things work well) 

---> System displays welcome message

System displays list of options: "1. Buy Ticket", "2. Admin", "3. Exit"

User will then chose an option by entering a number

System rshould recognise that an acceptable opition was chose 

System goes onto  the chosen functionality

Alternate Flows:
If user enters an invalid number, system shows error and redisplays menu
If user enters text instead of number, system shows error and redisplays menu

USE CASE 2: Customer Buys Ticket
Actor: Customer
Goal: Purchase a bus ticket
Main Success Scenario:
Customer selects the buy ticket option from main menu
System displays available ticket types with prices
Customer selects desired ticket
System calculates total payment
System confirms purchase
System returns to main menu

Alternate Flows:
If no tickets are available, system informs customer
If customer enters invalid selection, system shows error


USE CASE 3: Administrator Updates Prices
Actor: Administrator

Goal: Change ticket pricing

Main Success Scenario:

Admin selects "Admin" from main menu

System requests admin password

Admin enters valid password

System displays admin options including "Update Prices"

Admin selects ticket type and enters new price

System saves new price to file

System confirms update

Alternate Flows:

If wrong password, system returns to main menu

If invalid price entered, system shows error
