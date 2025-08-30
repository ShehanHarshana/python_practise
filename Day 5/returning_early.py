def say_hello(word):

    if len(word) > 3:
        return (f"{word}.... word length is grater than 3 ")

    print("hello")
    return "word length is less than 3"

print(say_hello("cat"))