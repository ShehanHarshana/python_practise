temps_for_a_week_per_day = [[0.0 for i in range(3)] for j in range(7)]

# temps_for_a_week_per_day = []
# for i in range (7) :
#     temp = []
#     for i in range (3) :
#         temp.append(0.0)
#
#     temps_for_a_week_per_day.append(temp)

print("OPTIONS \n \n"
      "add temparature \n"
      "avarage temprature \n"
      "view temparature \n"
      "max temparature \n"
      "avg temp per week \n"
      "exit")

while True:

    select_option = input("enter your option : ")

    if select_option == "add temparature":

        temp = float(input("enter a your temparature : "))
        day = int(input("select day for enter your data : "))
        hour = int(input("select hour for enter your temparature : "))

        if day > 7 or hour > 3:
            print("enter a valid daya and hour !!!")
        else:
            temps_for_a_week_per_day[day - 1][hour - 1] = temp

    elif select_option == "avarage temprature":

        avg_day = int(input("what do you want day : "))

        if avg_day > 7:
            print("enter a valid day !!!")
        else:
            avg = sum(temps_for_a_week_per_day[avg_day - 1]) / 3
            print(f"avarage temparature is for this day: {avg}")

    elif select_option == "view temparature":

        day = int(input("enter your date : "))
        hour = int(input("enter your hour : "))

        if day > 7 or hour > 3:
            print("enter a valid day and hour !!!")
        else:
            print(f"temparature is: {temps_for_a_week_per_day[day - 1][hour - 1]}")

    elif select_option == "max temparature":

        max_temp_day = int(input("enter a day : "))

        if max_temp_day > 7:
            print("enter a valid day !!!")
        else:
            print(f" max temparature is: {max(temps_for_a_week_per_day[max_temp_day - 1])}")

    elif select_option == "avg temp per week":

        tot_temp = 0

        for day in temps_for_a_week_per_day:
            sum_temp = sum(day)
            avg_per_day = sum_temp / 3
            tot_temp = tot_temp + avg_per_day

        avg_temp_per_week = tot_temp / 7

        print(f"avarage temparature per week: {avg_temp_per_week}")

    else:
        if select_option == "exit":
            break
