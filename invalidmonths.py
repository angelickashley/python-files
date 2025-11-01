months = int(input('input an integer between 1 to 12: '))

while((months!=1)) or ((months!=12)):
    print('this is not a valid input')
    months = int(input('input an integer between 1 to 12:'))

print()

if months == 1:
    print('this month is January')
elif months == 2:
    print('this month is February')
elif months == 3:
    print('this month is March')
elif months == 4:
    print('this month is April')
elif months == 5:
    print('this month is May')
elif months == 6:
    print('this month is June')
elif months == 7:
    print('this month is July')
elif months == 8:
    print('this month is August')
elif months == 9:
    print('this month is September')
elif months == 10:
    print('this month is October')
elif months == 11:
    print('this month is November')
elif months == 12:
    print('this month is December')