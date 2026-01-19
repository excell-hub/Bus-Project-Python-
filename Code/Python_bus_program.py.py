from TicketType_Class import TicketType  # rearranged my code to start with importing the ticket class 
import pandas as pd
import datetime

def show_simple_stats(tickets):
    """This will save alllll of your tickets to a CSV file"""
    print("\n=== Ticket Statistics ===")
    print(f"Total tickets: {len(tickets)}")
    
    if tickets:
        # as used later for admin this helps find cheapest and most expensive tickets 
        cheapest = min(tickets, key=lambda x: x.price)
        expensive = max(tickets, key=lambda x: x.price)
        
        print(f"Cheapest: {cheapest.name} - £{cheapest.price}")
        print(f"Most expensive: {expensive.name} - £{expensive.price}")
        
        # calcualting the averafe here then loading it frmo the csv file for use 
        avg = sum(t.price for t in tickets) / len(tickets)
        print(f"Average price: £{avg:.2f}")

def load_tickets_from_csv(filename="mobile_products.csv"):
    tickets = []

    try:  # makes sure it reads the csv file earlier mentioned 
        df = pd.read_csv(filename) # turning it into a data frame 
        
        # for each index and row it iterates through the dataframe using the attached method
        for index, row in df.iterrows():
            # converting it to pounds by finding topupprice row and dividing it 
            price_in_pounds = row['topup_price_in_pence'] / 100

            ticket = TicketType(
                name=row['topup_title'],
                price=price_in_pounds,
                ticket_id=index + 1,
                description=row['topup_description'],
                category=row['category_title'],
                duration=f"{row['topup_entitlement_value']} {row['topup_entitlement_unit']}" if pd.notna(row['topup_entitlement_value']) else "Flexible"
            )

            tickets.append(ticket)

        print(f"It has loaded:) {len(tickets)} tickets from {filename}")
        return tickets

    except FileNotFoundError:
        print(f"Hmmm.. There is an errorrrr | {filename} hasn't been found")
        return []
    except Exception as e:
        print(f"There has been an errprw tih reading the CSV file unfrortunately mate {e}")
        return []

#this function actually writes to 
def save_tickets_to_csv(tickets, filename="updated_tickets.csv"):#creates new file 
    "Saving tickets to a new csv file"
    
    try:
        ticket_data = []
        for i, ticket in enumerate(tickets):
            ticket_data.append({
                "ticket_id": i + 1,
                "name": ticket.name,
                "price": ticket.price,
                "category": ticket.category,
                "duration": ticket.duration,
                "description": ticket.description,
            })

        df = pd.DataFrame(ticket_data)#turns the dt that holds all the data from ticket_data into a table
        df.to_csv(filename, index=False) # wont show index 
        print(f"your tickets have been saved to your filename :)")
        return True

    except Exception as error:
        print(f"Someting wrongggggg, there is an error saving to csv: {error}")
        return False


tickets = load_tickets_from_csv("mobile_products.csv")

# Add at the top with other variables
customer_purchases = []


if not tickets:
    print("We will use the sample/placeholder data instead for now please, sorry about that mate")

    tickets = [
        TicketType("Dayrider Adult", 4.80, 1),  # All-day travel
        TicketType("Dayrider Group", 9.60, 3),
        TicketType("Weekly Ticket Adult", 19.00, 4),
        TicketType("Weekly Ticket Child", 13.00, 5),
        TicketType("Mango Monthly", 65.00, 6),
        TicketType("Single Journey Adult", 2.50, 7),
        TicketType("Single Journey Child", 1.70, 8),
    ]



def admin_login():  # creating functions for admin use 
    "Alright mate lets please check your password :)"
    print("\n" + "=" * 40)
    print("Admin Access Only")
    print("*" * 50)

    password = input("Please input the admin password: ")
    if password == "admin123":
        print("Password Correct | Admin Access Granted")
        return True
    else:
        print("Password Incorrect | Admin Access Denied")
        return False


def update_ticket_price(tickets): #function to allow us to update prices, kinda self explanatory tbf 
    "This function allows for chnges to be made to ticket prices"
    print("\n" + "=" * 50)
    print("Update ticket prices, dont make them too expensive, cost of living mate")
    print("=" * 40)

    for i, ticket in enumerate(tickets, 1):
        print(f"{i}. {ticket.display()}") #using .display which is a method creaeted in the class file 

    try: #variable for ticket number 
        ticket_num = int(input(f"\nTell me which ticket number pleasee? (1-{len(tickets)}): "))
        
        if 1 <= ticket_num <= len(tickets):
            selected_ticket = tickets[ticket_num - 1] #creating anew ticket to match the new price 
            print(f"\nSelected: {selected_ticket.name}: £{selected_ticket.price:.2f}")

            try:
                new_price = float(input("Enter the new price please (e.g., 4.50): £"))
                
                if new_price > 0:
                    old_price = selected_ticket.price
                    selected_ticket.price = new_price
                    print(f"price has been updated from £{old_price:.2f} to £{new_price:.2f}")
                    
                    # this will then save it to the csv after it updates
                    if save_tickets_to_csv(tickets):
                        print("Yayyyy!!!! the changes have indeed been saved successfully!")
                    else:
                        print("Problemmmm :( Changes made but could not save to file")
                    
                else:
                    print("Price needs to be positive mate")
                    
            except ValueError:
                print("Please enter a valid number that makes sense(e.g., 4.50)")
        else:
            print(f"Please enter a number between 1 and {len(tickets)}")
            
    except ValueError:
        print(" Cmon enter an actual number!")

def view_sales_statistics(tickets, sales_history=None):
    "This willl show sales statistics and is updated to show calculations"
    print("\n" + "=" * 40)
    print("Sales Stastics & Caclulations")
    print("=" * 40)
    
    if not tickets:
        print("No tickets available for statistics.")
        return
    
    # Calculatess some statistics
    total_tickets = len(tickets)
    average_price = sum(ticket.price for ticket in tickets) / total_tickets##key tells us what to compare, good as it works not just with basic numbers
    cheapest_ticket = min(tickets, key=lambda x: x.price) #lambda is kinda like algrebra call the object x then say x.price as thts twhat we lookin for 
    most_expensive_ticket = max(tickets, key=lambda x: x.price)
    
    # kind of filter out/separate tickets into categroies using for loops and allocate them to variables
    budget_tickets = [t for t in tickets if t.price < 5]#this is called list ocmpreension, your creating a list out of another list
    mid_tickets = [t for t in tickets if 5 <= t.price < 20]
    premium_tickets = [t for t in tickets if t.price >= 20]
    
    print(f"Total ticket T=types: {total_tickets}")
    print(f"The average ticket price: £{average_price:.2f}")
    print(f"Most Expensive: {most_expensive_ticket.name} - £{most_expensive_ticket.price:.2f}")
    print(f"Cheapest: {cheapest_ticket.name} - £{cheapest_ticket.price:.2f}")
    print()#price options belowwww
    print("Price Categories:")
    print(f" Budget (<£5): {len(budget_tickets)} tickets")
    print(f" Mid (£5-£20): {len(mid_tickets)} tickets")
    print(f" Premium (£20+): {len(premium_tickets)} tickets")
    print()
    
    # additionally calculate potential revenue examples
    print("Example Calculations:")
    for i, ticket in enumerate(tickets[:3], 1):  # Show for first 3 tickets
        print(f"\nExample {i}: {ticket.name}")
        print(f"   Price: £{ticket.price:.2f}")
        print(f"   5 tickets would cost: £{ticket.price * 5:.2f}")
        print(f"   10 tickets would cost: £{ticket.price * 10:.2f}")
        print(f"   20 tickets would cost: £{ticket.price * 20:.2f}")


def view_tickets_detailed(tickets):
    """Show all detailed ticket information"""
    print("\n" + "=" * 50)
    print("DETAILED TICKET INFORMATION")
    print("=" * 50)
    
    if not tickets:
        print("No tickets available.")
        return
    
    for i, ticket in enumerate(tickets, 1):
        print(f"\n[{i}] {ticket.display()}")
        print(f"   Category: {ticket.category}")
        print(f"   Duration: {ticket.duration}")
        print(f"   Description: {ticket.description}")
        print("-" * 50)

def admin_menu(tickets):
    while True:
        print("\n" + "=" * 40)
        print("ADMIN MENU :)")
        print("=" * 40)
        print("1. Update Ticket Prices")
        print("2. View Detailed Ticket Info") 
        print("3. View Sales Statistics")
        print("4. Save Tickets to CSV File")
        print("5. Exit to Main Menu")
        print("=" * 40)
        
        try:
            admin_choice = int(input("\nSelect option (1-5): "))
            
            if admin_choice == 1:
                update_ticket_price(tickets)
            elif admin_choice == 2:
                view_tickets_detailed(tickets)
            elif admin_choice == 3:
                show_simple_stats(tickets)  #additionally shows simple stats if wanted 
            elif admin_choice == 4:
                save_tickets_to_csv(tickets)  #this is a new function taht allows for saving 
            elif admin_choice == 5:
                print("Taking you back to main menu")
                break
            else:
                print("Please select 1-5")
                
        except ValueError:
            print("Please enter a number (1-5)")


# we need to first introduce the programme itself, with it being a ticket machine this means we will need to explain to them what it does
options = ["1: View All Available Tickets ",
           "Option 2: Select A Specific Ticket To purchase ",
           "Option 3: Exit Ticketing Programme",
           "Option 4: Admin Access(This is Staff Only)"
           ]

# so above we made the variable as to where we can ask them if they even want to get a ticket in the first placee and now we will introduce the actual programme

welcome = "Hey there this is the NCTX bus ticketing system, we are more than happy to have you please pick one of the options"
print(welcome)

# as mentioned we introduce the programme and use a variable called options carrying the 2 choices the user can make
# we follow up by using a for loop FOR every item under the options variable we call "option"
# we then print as option, meaning we are outputting each item in the list

# seems as though some of my code has disappeared 

try:
    while True:
        print("\n" + "-" * 40)
        
        for option in options:
            print(option)
            
        choice = int(input("\nWhat option would you like to pick please, enter either 1, 2, 3 or 4(admin only): "))  # underneath all this we then use input and allow user to select

        if choice == 1:  # show all the tickets!!! 
            print("\n" + "=" * 40)
            print("THESE ARE ALL THE AVAILBALE TICKETS")
            print("=" * 40)
            for ticket in tickets:
                print(f" {ticket.display()} ")  # using the display method created in the class file

            print("+" * 40)  # btw using all of this just helps format everything nicely

        elif choice == 2:  # now this is if theyre money ready and wanna select a ticket

            print("\n" + "=" * 40)
            print("Select A Ticket, Any Ticket :)")
            print("=" * 40)

            # displaying tickets again so they can chose, but this time we use enumerate to index them 
            # one dictates where it counting/enumerating starts 
            for i, single_ticket in enumerate(tickets, 1):  # enumerate just helps with indexing when looping
                print(f" {i}. {single_ticket.display()}")

            print("=" * 40)
            
            # allows user to select ticket 
            try:
                ticket_choice = int(input(f"\nwhich ticket would you like pleasee? (1-{len(tickets)}): "))
                # handle user input depending on input 
                if ticket_choice < 1 or ticket_choice > len(tickets):
                    print(f"ERROR, Come on now, pleaseee enter a ticket that is between 1 and {len(tickets)}")
                    continue  # what this does is it skips the loop, if the statement is true, usually used with if loops

                selected_ticket = tickets[ticket_choice - 1]  # we are creating a new variable where

                while True:
                    try:
                        quantity = int(input(f"How many '{selected_ticket.name}' tickets?: "))
                        if quantity <= 0:
                            print("Quantity must be 1 at least please")
                            continue  # return wack to while true that starts this specific, looping until we get a proper number put in
                        break
                    except ValueError:  # kind of in my head acts as an elif, pairs with the initial try to handle incorrect inputs elif(Just incase) if anything goes wrong
                        print("Please enter a valid number")

                # well kinda self explanatory but yeah this shows the total 
                total = selected_ticket.price * quantity  # here we are recalling the price attribute from the class

                # receipt
                print("\n" + "=" * 40)
                print("NCTX TICKET RECEIPT")
                print("=" * 40)
                print(f"Ticket:            {selected_ticket.name}")
                print(f"Price Each:        £{selected_ticket.price:.2f}")
                print(f"Quantity:          {quantity}")
                print(f"Total:             £{total:.2f}")
                print("\nThank You For Purchasing")
                print("=" * 40)

                # just to confirm and go through with purchase 
                confirm = input("\nPlease confirm your purchase? (yes/no): ").lower()

                if confirm == "yes" or confirm == "y":
                    # Record the purchase
                    customer_purchases.append({
                        "ticket": selected_ticket.name,
                        "quantity": quantity,
                        "total": total,
                        "time": datetime.datetime.now().strftime("%H:%M:%S")
                    })
                    
                    print("Your purchased ticked has been confirmed, thank you for shopping with NCTX!!!")
                    
                    # Show purchase stats
                    print(f"\n Today's purchases: {len(customer_purchases)}")
                    today_total = sum(p["total"] for p in customer_purchases)
                    print(f"   Total revenue today: £{today_total:.2f}")
                else:
                    print("Your purchase has unfortunately been cancelled")
        
            except ValueError:
                print("PLease Enter Valid response")
                
        elif choice == 3:
            print("\nThank you for using NCTX Bus Ticketing System!")
            print("Goodbye")
            break

        elif choice == 4:
            if admin_login():
                admin_menu(tickets)

        else:
            print("\n Please Enter 1, 2, 3 or 4 only.")

except ValueError:  # prints if number is not entered 
    print("Please enter a number (1, 2, 3 or 4), not text please")
