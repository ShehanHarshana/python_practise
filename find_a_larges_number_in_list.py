list_1 = [12 ,15 , 50 ,18 ,91 ,60]

if list_1 :
    max_num = list_1[0]

    for num in list_1 :
        if num > max_num :
            max_num = num
    print(f"max number is : {max_num}")
else :
    print("the list is empty")