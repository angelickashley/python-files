#Angelic Kyle Ashley
#06.11.24

days = int(input('Enter days of car hire required: '))
money = 80

if days <3:
    rate = 80
elif days <7:
    rate = 70
elif days <10:
    rate = 60
elif days <14:
    rate = 55
else:
    rate = 50

total = rate*days
total = format(total,'.2f')
print(f'Total amount payable is €{total}')

