#This file only has the code for the TicketType class that I have created the main reason for separting it just helps keeps things organised
#also is good practice to learn how to call classes that are in a differnet python file




class TicketType: #here we are just I guess starting off the class,similar to announcing that we want a ticket and the type 

                                                       #the ="" makes these attributes optional, meaning it doesnt have to necessarily be used 
    def __init__(self,name, price, ticket_id, description="", category="", duration=""): #thnk of this step as creating the instructions for what each ticket will be
#self is also a placeholder for each inividual empty type of ticket,
#simply we are saying all tiickets will have a name, price and a ticket id but we technically havent added it as attributes yet 

#self is the object itself from my udnerstanding
        
        self.name = name #here we are now actually assinngng the attributes to using the placeholder(self) 
        self.price = price
        self.ticket_id = ticket_id
        self.category = category

    def display(self): #creating a method which is our object can do which in this case is display
        return f"{self.ticket_id}: {self.name} | £{self.price} ({self.duration})"#under the indention we are determining how it should display
