
words = []

frequencies = {}

while True:
    word = input("Enter words or press 1 to exit : ")

    if word == "1":
        break
    words.append(word)

count = 0

# time complexity high


# for word in words :
#     com_word = word
#     for word in words:
#         if com_word == word :
#             count += 1
#     print(f"{com_word} this word count is {count}")


for word in words :
    if word not in frequencies.keys():
        frequencies[word] = 1
    else:
        frequencies[word] += 1

print(frequencies)