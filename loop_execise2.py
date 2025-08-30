co = int(input("enter number :- "))
if co <= 0 :
    print("invalid input ! ")
elif co == 1 :
    print(co)
else :
    count = 0
    while True :
        count = count + 1
        if co % 2 == 0 :
            co = co // 2
            if co == 1 :
                print(co)
                print(count)
                break
        else :
            co = 3 * co + 1