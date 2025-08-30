three_dem = [
    [[1,2,3,4], [1,2,3,4]],
    [[1,2,3,4], [1,2,3,4]],
    [[1,2,3,4], [1,2,3,4]]
     ]


print(three_dem[0][0][0])

for i in three_dem:
    for j in i:
        for k in j:
            print(k, end=' ')
        print('\n')

for array in three_dem:
    for element in array:
        for elements in element:
            print(elements)
