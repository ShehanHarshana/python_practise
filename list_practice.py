num_list = []
while True :
    number = int(input("enter a number :- "))
    if number == 0 :
        break
    else :
        num_list.append(number)

tot_sum = 0
for i in num_list :
    tot_sum = tot_sum + i

print (f"total valuve is :- {tot_sum}")
