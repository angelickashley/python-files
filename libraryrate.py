#Angelic Kyle Ashley
#06.11.24

days = int(input('Enter number of days book borrowed: '))

if days <=14:
    rate = 0
    print('There is no overdue fee')
else:
    rate = .20
    total = rate*days
    total = format(total,'.2f')
    print(f'You must pay a fine of €{total}')    