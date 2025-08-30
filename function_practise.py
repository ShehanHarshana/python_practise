list_1 = [20, 10, 20, 50, 60, 80, 7, 11]


def even(list_1):
    even_list = [even for even in list_1 if even % 2 == 0]
    return even_list


print(even(list_1))


def test():
    print(f"number from function is - {number} ")


number = 10

test()

print(number)
