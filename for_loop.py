for i in range (10 , -1 , -1) :
    print(i)

tot_num_of_even = 0
tot_num_of_odd  = 0
for i in range(1 , 101 ) :
    if i % 2 == 0 :
        tot_num_of_even += 1
    else :
        tot_num_of_odd += 1

print(f"even number count = {tot_num_of_even}" )
print(f"odd number count = {tot_num_of_odd}" )
