
from TicketType_Class import TicketType # rearranged my code to start with importing the ticket class 

tickets = [
     TicketType("Dayrider Adult", 4.80, 1), # All-day travel
     TicketType("Dayrider Group", 9.60, 3),
     TicketType("Weekly Ticket Adult", 19.00, 4),
     TicketType("Weekly Ticket Child", 13.00, 5),
     TicketType("Mango Monthly", 65.00, 6),
     TicketType("Single Journey Adult", 2.50, 7),
     TicketType("Single Journey Child", 1.70, 8),
     ]
     
# we need to first inroduce the programme itself, with it being a ticket machine this means we will need to explain to them what it does
options = [("1: View All Available Tickets "), ("Option 2: Select A Specific Ticket To purchase "), ("Option 3: Exit Ticketing Programme")]

#so above we made the varable as to where we can ask them if they even want to get a ticket in the first placee and now we will introudce the actual programme

welcome = ("Hey there this is the NCTX bus ticketing system, we are more than happy to have you please pick one of the options")
print(welcome)

#as mentioned we introduce the programme and use a variable called options carrying the 2 choices the user can make
#we follow up bny using a for loop FOR every item under the options variable we  call "option"
# we then print  as option, meaning we are outputting each item in the list

#seems as though some of my code has disappeared 

try:
    while True:
        print("\n"+ "-" * 40) 
        
        for option in options:
            print(option)


            
        choice = int(input("\nWhat option would you like to pick please, enter either 1 or 2 or if you would like to exit 3: "))#underneath all this we then use input and allow user to select

        if choice == 1: #show all the tickets!!! 
            print("\n" + "=" * 40)
            print("THESE ARE ALL THE AVAILBALE TICKETS")
            print("=" * 40)
            for ticket in tickets:
                print(f" {ticket.display()} ") #using the display method created in the class file

            print("+" * 40) #btw using all of this just helps format everything nicely

        elif choice == 2: #now this is if theyre money ready and wanna selcet a ticket

            print("\n" + "=" * 40)
            print("Select A Ticket, Any Ticket :)")
            print("=" * 40)

            #displaying tickets again so they can chose

            for i, single_ticket in enumerate(tickets, 1): #enumerate just helps with indexing when looping
                print(f" {i}. {single_ticket.display()}")
            print("=" * 40)
            print("(You will be able to purchase soon!)")

        elif choice == 3:
            print("\nThank you for using NCTX Bus Ticketing System!")
            print("Goodbye")
            break

        else:
            print("\n Please Enter 1, 2 or 3 only.")            

            
except ValueError:# prints if number is not entered 
    print("Please enter a number (1 or 2) not text please")


