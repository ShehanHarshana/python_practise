z = 10

def scope_test():

    global z

    z = 20
    print(f"I know you - {z} ")

scope_test()
print(z)