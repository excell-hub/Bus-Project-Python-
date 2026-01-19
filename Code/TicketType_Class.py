#This file only has the code for the TicketType class that I have created the main reason for separting it just helps keeps things organised
#also is good practice to learn how to call classes that are in a differnet python file
class TicketType:  #here we are just I guess starting off the class,similar to announcing that we want a ticket and the type 


    def __init__(self, name, price, ticket_id, description="", category="", duration=""): #self is also a placeholder for each inividual empty type of ticket,
#simply we are saying all tiickets will have a name, price and a ticket id but we technically havent added it as attributes yet 

#self is the object itself from my udnerstanding

        self.name = name  #here we are now actually assinngng the attributes to using the placeholder(self) 
        self.price = price
        self.ticket_id = ticket_id
        self.description = description  
        self.category = category        
        self.duration = duration        

    def display(self):  #creating a method which is our object can do which in this case is display
        # Show the most important info in main display
        base_info = f"{self.ticket_id}: {self.name} - £{self.price:.2f}"
        
        # Add duration if available
        if self.duration and self.duration != "Flexible":
            base_info += f" ({self.duration})"
        
        return base_info
    
    def display_full(self):  # new method to display fdetail 
        # Show ALL information for detailed view
        return f"""
Ticket ID: {self.ticket_id}
Name: {self.name}
Category: {self.category}
Price: £{self.price:.2f}
Duration: {self.duration}
Description: {self.description}
        """
