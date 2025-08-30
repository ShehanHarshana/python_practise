list_with_dups = [2,2,2,5,6,7,8,8,8,9]
new_list = []
for i in list_with_dups :
    if i in new_list :
        continue
    else :
        new_list.append(i)
print("new list :- " , new_list)