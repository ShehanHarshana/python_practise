book_names = ["science" , "maths" , "history" , "harry potter" , "silo" , "hath pana"]

print(book_names)

print(book_names[0])

book_names[0] = "severence"

print("updated list" , book_names)

book_names[3] = book_names[5]

print("updated list after assinging 5th index to 3rd index " , book_names)

del book_names[0]

print("updated list after deleting " , book_names)

print("length of the list " , len(book_names))

# print(book_names[13])  error

book_names.append("madol duva")

print("list after appending element get appended at the end of the list" , book_names)

print(book_names[-1])

for book_name in book_names :
    print(book_name)

book_names.insert(0 ,"sharlok homes")

print("updated list after adding element at 0 index " , book_names)

# book_names[0].append("ict")    error