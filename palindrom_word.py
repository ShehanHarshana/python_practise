word = input("input word : ")
new_word = []

for i in word :
    new_word.append(i)
copy_list = new_word[:]
new_word.reverse()
if copy_list == new_word :
    print("this word is palindrome")
else:
    print("this word is not palindrome")



# second solution

word = input("input word : ")

if word == word[::-1] :
    print("palindrome")
else :
    print("not palindrome")

