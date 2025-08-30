is_member = input("are you member (yes/no):- " ).lower() == "yes"
bill_value = int(input("enter your bill valuve :- "))
is_coupons = input("are you useing a coupon (yes/no) :- ").lower() == "no"
buying_item = input("are you buying vegitable (yes/no) :- ").lower() == "yes"

if is_member and bill_value > 5000 and is_coupons and buying_item :
    discount = bill_value * 0.20
    print(f"congrajulations you have a 20% discount it is :- {discount}")
else :
    print("sorry , you haven't discount ! ")