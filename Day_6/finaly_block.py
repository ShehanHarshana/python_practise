try:
    # "database connection closing"   this is a use case
    integer_input = int(input("Enter an integer : "))
except Exception as e:
    print("Error occured ", e)
else:
    print("no exception occured ")
finally:
    print("Executed no matter what")
