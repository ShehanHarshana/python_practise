while True :
    enter_number_of_eggs = int(input("Enter number of eggs : "))
    egg_capacity_of_one_box = 12

    number_of_full_box = enter_number_of_eggs // egg_capacity_of_one_box
    number_of_reaming_eggs = enter_number_of_eggs % egg_capacity_of_one_box

    print(f"Number of box :- {number_of_full_box}")
    print(f"Number of reaming eggs :- {number_of_reaming_eggs}")

    yes_or_no = input("Do you want to continue y/n :- " )

    if yes_or_no == 'n' :
        break

num = 0
while num < 10 :
    num += 1  #num = num + 1 
    print(num)