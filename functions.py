# functions are part of code that are reusable code
# place () after the function name to invoke it

def happy_birthday(name, age):
    print("Happy Birthday to you {}".format(name,))
    print("You are {age} years old".format(age=age))
    #print("Happy birthday to you")

happy_birthday("cynthia", 20)
happy_birthday("japhes", 20)
happy_birthday("Joseph", 20)

def display_invoice(username, amount, due_date):
    print("Hello: {} !".format(username))
    print("You have a bill of {} KSH ".format(amount))
    print("You have an expiration date of {} ".format(due_date))

display_invoice("cynthia", 2000, "06.02.2026")

def notion(username, venue, date ):
    print("Hello: {} !".format(username))
    print("Our event will be held at {} ".format(venue))
    print("It will be on date {} ".format(date))

notion("Cynthia", "Cementer", "06.02.2026")

#return = is a statement to end a function
#     and send a result back to the caller

def add (a, b):
    z = a + b
    return z
def subtract (a, b):
    z = a - b
    return z
def multiply(a, b):
    z = a * b
    return z
def divide(a, b):
    z = a / b
    return z

print(add(3,4))
print(subtract(3,4))
print(multiply(3,4))
print(divide(3,4))

def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last
full_name = create_name("Japhes", "Murithi")
print(full_name)