contact = {}

def get_user_number():
    print("""
    press no 01 = add new contact number
    press no 02 = search a contact number
    press no 03 = delete a contact number
    press no 04 = exit
    """)


def add_new_contact(name, phone_no):


    if name in contact:
        contact[name].append(phone_no)
    else:
        contact[name] = [phone_no]


def  search_contact(name):

    #user_name = str(input("Enter name: "))

    if contact in name:
        print(contact[name])
    else:
        print("this number isn't this contact number......")

def delete_contact(name):

    #delete_name = str(input("Enter name of delete contact: "))

    if name in contact:
        del contact[name]
    else:
        print("not contact....")


def application():

    while True:
        get_user_number()

        user_input_number = int(input("Enter Number: "))

        if user_input_number == 1:
            name = str(input("Enter Name: "))
            phone_no = int(input("Enter contact Number: "))

            add_new_contact(name,phone_no)

        elif user_input_number == 2:
            name = str(input("Enter Name: "))
            search_contact(name)

        elif user_input_number == 3:
            name = str(input("Enter Name: "))
            delete_contact(name)

        elif user_input_number == 4:
            exit()
        else:
            print(f"enter a valid input.... {user_input_number} this is a invalid input....!")
            continue

        print(contact)

application()
print(contact)