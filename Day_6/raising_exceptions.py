def check_age(age):
    if age <= 0:
        raise ValueError("Age cannot be less than zero ")

    print(f"your age is {age}")


def division(num1, num2):

    print(num1 / num2)

try:

    division(5, 0)

except ZeroDivisionError as a:
    print("Error occured", a)

try:
    Age = int(input("Enter a your age : "))
    check_age(Age)
except TypeError as e:
    print("Type Error occured", e)
except ValueError as e:
    print("Value Error occured", e)