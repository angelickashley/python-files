#Angelic Kyle Ashley
#06.11.24

mile = 1.6
distance = int(input('Enter 1 to convert miles to kilometers and 2 for kilometers to miles: '))
value = int(input('Enter the numerical value for distance: '))

if distance == 1:
    print(f'The value in kilometers is {value*1.6}')
    
elif distance == 2:
    print(f'The value in metres is {value/1.6}')
    
else:
    print('You are only allowed to press 1 or 2')