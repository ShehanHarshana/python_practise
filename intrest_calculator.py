enter_amount = float(input("Enter your amount :- "))
enter_how_many_years = int(input("Enter how many years :- "))
enter_persontage = int(input("Enter_persontage :- "))

if enter_how_many_years == 0 :
    print("please enter valid number of years ")
else :
    intrest_for_one_year = enter_amount / 100 * enter_persontage
    intrest_for_all_years = intrest_for_one_year * enter_how_many_years

    full_payment_end_of_the_all_years = intrest_for_all_years + enter_amount

    print("full payment is :- ", full_payment_end_of_the_all_years)
