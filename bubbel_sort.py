sort_list = [ 15 , 12 , 48 , 96 , 78 , 23 ,11 , 2 ,5 , 8 , 1 , 5 , 4 ]

for j in range ( len(sort_list)) :

    for i in range ( len(sort_list) - 1 - j ):

        if sort_list [ i ] > sort_list [ i + 1 ] :

            sort_list [ i ] , sort_list [ i + 1 ] = sort_list [ i + 1 ] , sort_list [ i ]

print(sort_list)

number = [ 1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 ]

# number_copy = number # don't do this for get list copy
number_copy = number[:] # use this for get list copy

number_copy[0] = 85

print(number)
print(number_copy)