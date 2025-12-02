<<<<<<< HEAD
options = ["1 what type of ticket would you like:", "option 2 List all the ticket types"]
=======
# we need to first intoruydce the programme itself, wuith it being a ticket machine this means we will need to explain to them what it does
>>>>>>> 46b0dc0d71041ee4a378bb2bacca3a0d551a8261

options = [("Option 1: Do you want a ticket "), ("Option 2: WHat ticket would you like to get please")]

#so above we made the varable as to wehere we can ask them if they even want to get a ticket in the first placee and now we will introudce the actual programme

welcome = ("Hey there this is the NCTX bus ticketing system, we ar emore than happy to have you please pick one of the options")
print(welcome)

#as mentioned we intorudce the programme and use a variable called options carrying the 2 choices the user can make
#we follow up bny using a for loop FOR every item under the options variable we  call "option"
for option in options:
    print(option)# we then print  as option, meaning we are outputting each item in the list 
choice = int(input("What option would you like to pick please, enter either 1 or 2 "))#underneath all this we then use input and allow user to select
if choice != 1 or choice != 2: #we use an if to introduce error handling just in case 
    print(("you have selcted: "),options[choice - 1]) # we then print its key to know we unindent it as its not longer in the for loop and we do -1 just to make the code more user friendly
else:
    print("You have put in an incorrect input choice") 


#this is limited because it only considers the two options but what if someone typpes something other than 1 and 2


<<<<<<< HEAD
if choice == 0:
    print("You chose: Choose a ticket type")
elif choice == 1:
    print("You chose: List the ticket types")
else:
    print("Invalid choice! Please try again.")
=======
>>>>>>> 46b0dc0d71041ee4a378bb2bacca3a0d551a8261
