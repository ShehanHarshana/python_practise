student = {"name" : "Shehan",
           "age": 20,
           "address" : "Dambulla",
           "contact" : ["387874545","34778378","397649749646"]

           }

print(student)

student["contact"].append("76543")


student["age"] = 45

print(student)

for key in student.keys():
    print(f"printing are keys: {key}")

for value in student.values():
    print(f" printing are value: {value}")

for key,val in student.items():
    print(f"key is {key}. value is {val}")