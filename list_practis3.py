pro_list = ["chocolate" , "vanila" , "strobary" , "frut And nut"]

cart = []

print(
    "add cart \n" ,
    "view last item \n" ,
    "remove last item \n" ,
    "clear cart \n"  ,
    "remove product \n" ,
    "exit"
)
while True :

    option = input("enter your option").lower()

    if option == "add cart" :

        add_cart = input("enter product :- ")

        if add_cart in pro_list :
            cart.append(add_cart)
        else :
            print("this product have a product list")

    elif option == "view last item" :

        if len(cart) > 0 :
            print("last item is :- " , cart[-1])
        else :
            print("this cart is empty")

    elif option == "remove last item" :

        if len(cart) > 0 :
            cart.pop()
        else :
            print("this cart is empty")

    elif option == "clear cart" :

        if len(cart) > 0 :
            cart.clear()
        else :
            print("this cart is empty")

    elif option == "remove product" :

        remove_pro = input("enter product")

        if remove_pro in cart :
            cart.remove(remove_pro)
        else :
            print("this product havenot in the list ! ")

    else :

        if option == "exit" :
            break

print("you select items are :- " , cart)