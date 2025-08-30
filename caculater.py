take_first_number = int(input("Enter a first number : "))
take_second_number = int(input("Enter a second number : "))


def adishan(take_first_number, take_second_number):
    return take_first_number + take_second_number


def substraction(take_first_number, take_second_number):
    return take_first_number - take_second_number


def multiply(take_first_number, take_second_number):
    return take_first_number * take_second_number


def multification(take_first_number, take_second_number):
    return take_first_number ** take_second_number


def division(take_first_number, take_second_number):
    if take_second_number == 0:
        print("can't divided by zero")
    else:
        return take_first_number / take_second_number


def flor_division(take_first_number, take_second_number):
    if take_second_number == 0:
        print("can't divided by zero")
    else:
        return take_first_number // take_second_number


def modulas(take_first_number, take_second_number):
    if take_second_number == 0:
        print("can't divided by zero")
    else:
        return take_first_number % take_second_number
