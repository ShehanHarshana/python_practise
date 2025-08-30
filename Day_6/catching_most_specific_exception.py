try:
    integer_input = int(input("Enter an integer : "))
    print("adad" + integer_input)
except TypeError:
    print("Type Error occured")
except ValueError:
    print("Value Error occured")

try:
    integer_input = int(input("Enter an integer : "))
    print("adad" + integer_input)

except (TypeError , ValueError):
    print("Error Occured")