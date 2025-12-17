


# we need to first inroduce the programme itself, with it being a ticket machine this means we will need to explain to them what it does
options = [("Option 1: Do you want a ticket "), ("Option 2: What ticket would you like to get please"), ("option 3 I have already selected")]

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


            
        choice = int(input("What option would you like to pick please, enter either 1 or 2 or if you have already selected 3: "))#underneath all this we then use input and allow user to select
        if choice == 1 or choice == 2: #we use an if to introduce error handling just in case
            print(("you have selcted: "),options[choice - 1]) # we then print its key to know we unindent it as its not longer in the for loop and we do -1 just to make the code more user friendly
        elif choice == 3:#once true while loop will end 
            print("Goodbye!")
            break
        else:
            print("You have put in an incorrect input choice")  #this is limited because it only considers the two options but what if someone typpes something other than 1 and 2
            

except ValueError:# prints if number is not entered 
    print("Please enter a number (1 or 2) not text please") 

class TicketType: #here we are creating a class which is a template that ca be used for ticket types later 
    def __init__(self,name, price, ticket_id): # defining attributes which are the characteristics 
        self.name = name
        self.price = price
        self.ticket_id = ticket_id

    def display(self): #creating a method which is something the object can do in this case it's displaying
        return f"{self.ticket_id}: {self.name} - £{self.price}"

#now i will just attempt making an object

Ticket1 = TicketType("Adult Day", 5.00, 1) #these are teh actual objects being made 
Ticket2 = TicketType("Child Day", 3.00, 2)
Ticket3 = TicketType("Week Pass", 20.00, 3) 



print(Ticket1.display())
print(Ticket2.display())
print(Ticket3.display())

print("\n=== Direct Attribute Access ===")
print(f"Ticket 1 name: {Ticket1.name}")
print(f"Ticket 2 price: £{Ticket2.price}")
print(f"Ticket 3 ID: {Ticket3.ticket_id}")








