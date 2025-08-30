# ticket price calculator

while True :

    height = float(input("Enter your height :- "))
    age = int(input("Enter your age :- "))
    ticket_price = 1000

    if height <= 1.2 :
        print("not eligible for the ride")
    elif age < 18 :
        ticket_price = ticket_price - (ticket_price * 0.20 )
        print("your ticket price is :- " , ticket_price )
    elif 18 <= age <= 60 :
        print("your ticket price is :- " , ticket_price)
    else  :
        ticket_price = ticket_price - (ticket_price * 0.5 )
        print("your ticket price is :- " , ticket_price)

    your_condition = input("do you want to continue this process (y/n) :- ")

    if your_condition == 'n' :
        break