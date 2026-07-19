import calendar

month = int(input("Enter your month no.= "))

if 1 <= month <= 12:
    print("It's", calendar.month_name[month])
else:
    print("Wrong Input")