cartype = int(input("Enter which car you prefer[1,2,or 3]: "))
c = cartype
if cartype == 1:
    days = int(input("how many days do you want to hire?: "))
    print(f"Your total for {days} days fee is €{days*75}")
elif cartype == 2:
    days = int(input("how many days do you want to hire?: "))
    print(f"Your total for {days} days fee is €{days*100}")
elif cartype == 3:
    days = int(input("how many days do you want to hire?: "))
    print(f"Your total for {days} days fee is €{days*100}")
else:
    print('Thank you for using my program')