#this is strictly a demonstration file to show what the the class(TicketType) can do
#focused on showing different use cases



from TicketType_Class import TicketType #imports tickettype from other file

def demonstrate_customer_view():
    #Shows how a customer can interact with the tickets for example
    #for example what if a customer purchases a ticket and all the information
    #this can be solved by utilising the display method to show everything

    print("=" * 60)
    print("DEMONSTRATION 1: Customer Perspective")
    print("Context: a customer is looking at all the possible tickets and wants to see specifically name and price to decide")
    print("this can be solved using the display method\n")

    adult_ticket = TicketType("Child Week Pass", 15, 1)  #making a ticket object
    child_ticket = TicketType("Adult Week Pass", 20, 2)   #another ticket object

    print("The customer would see:")
    print(f"   → {adult_ticket.display()}")  #using the display method to show everything
    print(f"   → {child_ticket.display()}\n")

    print("they would see the name and price")

def demonstrate_admin_view():
    #Shows how admins or staff would use tickets
    #They might need to find specific tickets by ID

    print("=" * 60)
    print("DEMONSTRATION 2: Admin Perspective")
    print("Context: admin needs to find the ticket with ID 102")
    print("they use the ticket_id to search through tickets\n")

    #making a few ticket objects
    tickets = [
        TicketType("Adult Day Pass", 5.00, 101),
        TicketType("Child Day Pass", 3.00, 102),
        TicketType("Weekly Pass", 20.00, 103)
    ]

    search_id = 102  #the ID we're looking for
    
    print(f"Admin searches for ticket with ID {search_id}:")
    
    for ticket in tickets:  #checking each ticket
        if ticket.ticket_id == search_id:  #if the ID matches
            print(f"   → found: {ticket.name} (ID: {ticket.ticket_id})")
            print(f"      full details: {ticket.display()}") #this solves the problem of finding tickets which would be important for admin

    print("\nwhy admins need the ticket_id:")
    print("• IDs are unique, names might not be")
    print("• easy to search: compare numbers instead of text")
    print("• databases usually use IDs to find records")

#running all the demonstrations
if __name__ == "__main__":
    demonstrate_customer_view()
    demonstrate_admin_view()
    
    print("\n" + "=" * 60)
    print("SUMMARY: Same TicketType class, two different uses!")
    print("1. Customer → uses display() method (sees everything formatted)")
    print("2. Admin → uses .ticket_id attribute (needs to find specific tickets)")
    print("=" * 60)
