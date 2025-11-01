#Angelic Kyle Ashley
#07.11.24
#Type of triangle

Side1 = int(input('Enter the first side: '))
Side2 = int(input('Enter the second side: '))
Side3 = int(input('Enter the third side: '))

if Side1 == Side2 == Side3:
    print('This is an equilateral triangle')
elif Side1 == Side2 or Side2 == Side3 or Side1 == Side3:
    print('This is an isosceles triangle')
else:
    print('This is a scalene triangle')
