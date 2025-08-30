number = []

for i in range (20) :
    number.append(i)
print("number after appending :- " , number)

number.pop()

print("list after using pop with no index :- " , number )

number.pop(1)

print("list after using pop with an index :- " , number)

number.remove(2)

print("removed the first occurence in the list :- " , number)

if 13 in number :
    print("yes number 13 is in the list")

number.clear()

print("whole list is cleared " , number )
