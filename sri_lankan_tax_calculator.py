enter_your_monthly_income = int(input("Enter your annual income for calculation :- "))

enter_your_year_income = enter_your_monthly_income *  12

if enter_your_year_income <= 1200000 :
    print("no taxes")
else :
    taxable_income = enter_your_monthly_income - 1200000

    if taxable_income <= 500000 :
        first = (taxable_income / 100 * 6) / 12
        print("your monthly tax amount is :- " , first)
    elif taxable_income <= 1000000 :
        second = ((500000 / 100 * 6) + ((taxable_income - 500000) / 100 * 16)) / 12
        print("your monthly tax amount is :- " , second)
    elif taxable_income <= 1500000 :
        third = ((500000 / 100 * 6) + (500000 / 100 * 16) + ((taxable_income - 1000000) / 100 * 18)) / 12
        print("your monthly tax amount is :- ", third)
    elif taxable_income <= 2000000 :
        forth = ((500000 / 100 * 6) + (500000 / 100 * 16) + (500000 / 100 * 18) + ((taxable_income - 1500000) / 100 * 24)) / 12
        print("your monthly tax amount is :- ", forth)
    elif taxable_income <= 2500000 :
        fifth = ((500000 / 100 * 6) + (500000 / 100 * 16) + (500000 / 100 * 18) + (500000 / 100 * 24) + ((taxable_income - 2000000) / 100 * 30)) / 12
        print("your monthly tax amount is :- ", fifth)
    else :
        over  = ((500000 / 100 * 6) + (500000 / 100 * 16) + (500000 / 100 * 18) + (500000 / 100 * 24) + (500000 / 100 * 30) + ((taxable_income - 2500000) / 100 * 36)) / 12
        print("your monthly tax amount is :- ", over)
