def get_birth_year(current_year, birth_year):

    return current_year - birth_year


def classify_age(age):

    if age < 13:
        return "child"
    if age < 18:
        return "Teen"
    if age < 50:
        return "Adult"

    return "senior citizen"

def run_classifire():

    current_year = int(input("current year: "))
    birth_year = int(input("birth year: "))

    age = get_birth_year(current_year, birth_year)

    print(f'you are {age} years old and you are {classify_age(age)}')

run_classifire()