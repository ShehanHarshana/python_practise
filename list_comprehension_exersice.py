hours_list = []
for i in range (7) :
    hours = int(input("enter your count of sleeping hours to day : "))
    hours_list.append(hours)
tot = 0
for i in hours_list :
    tot = tot + i
avg = tot // len(hours_list)

print(f"avarage sleeping hourse for week : {avg}")

days = [hours for hours in hours_list if hours > 8]
print(f"count of days for sleeping 8 hours : {len(days)} ")