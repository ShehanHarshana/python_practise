word = input("enter a word :- ")
word.lower()
for later in word :
    if later == "a" or later == "e" or later == "i" or later == "o" or later == "u" :
        continue
    else :
        print(later , end="")

