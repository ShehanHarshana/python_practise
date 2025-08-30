students = { }

def add_student(student_id, student_name, student_age, student_address, student_contact):

    if student_id in students:
        print("student id already: ")
    else:
        student = {
            "id" : "001",
            "name": "sanjana",
            "age": 12,
            "address" : "mathara",
            "contact" : 34555,
            "mark" : {
                "math": 60,
                "science": 79,
                "history": 92
            }

        }
        student[student_id] = student

        print(students)



def update_student_name(student_id, new_name):

    update_student_id = int(input("Enter Id: "))

    if update_student_id == student_id:
        new_name = str(input("Enter New Name: "))

        students[student_id]["name"] = new_name
    else:
        print("student doesn't exits... ")



def add_marks(student_id):
    if student_id in student_id:
        mark_math = int(input("math"))
        mark_science = int(input("science"))
        mark_history = int(input("history"))

        students[student_id]["mark"] = {
            "math": mark_math,
            "science": mark_science,
            "history": mark_history
        }

        print("mark add successfully")


def view_marks(student_id):

    if student_id in students:
        if "mark" in students[student_id].keys():
            for key, val in students[student_id]["mark"].items():
                print(f"Subject: {key}. Mark: {val}")
        else:
            print("no mark available for this student")
    else:
        print("not founded")

def grade_student():
    for student_id, student in students.items():
        if "mark" in student:
            total_marks = 0
            for mark in student["mark"].values():

                total_marks += mark

            if total_marks/len(students["mark"].keys()) > 50:
                print(f"{student['name']} - pass")

            else:
                print(f"{student['name']} is fail...")

while True:

    print("""
    
    Student Management System
    =========================
    press 1 to add a student
    press 2 to update student name
    press 3 to add student mark
    press 4 to view student mark
    
    """)

    choice = int(input("enter choice: "))

    if choice == 1:

        user_inputs = []
        for field in ["student_id", "student_name", "student_age", "student_address", "student_contact" ]:
            user_input = input(f"Enter {field}: ")
            user_inputs.append(user_input)

        student_id, student_name, student_age, student_address, student_contact = user_inputs
        add_student(student_id, student_name, student_age, student_address, student_contact)

    if choice == 2:


    if choice == 3:















