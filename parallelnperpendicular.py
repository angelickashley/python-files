print('enter coefficients for the first line (ax + by + c = 0): ')
a1 = float(input('a1: '))
b1 = float(input('b1: '))
c1 = float(input('c1: '))

print('enter coefficients for the second line (ax + by + c = 0): ')
a2 = float(input('a2: '))
b2 = float(input('b2: '))
c2 = float(input('c2: '))

if b1 == 0 and b2 == 0:
    print('both lines are vertical and thus parallel')
elif b1 == 0:
    print('the first line is vertical')
elif b2 == 0:
    print('the first line is vertical')
else:
    slope1 = -a1/b1
    slope2 = -a2/b2
    print(f'The slope of the first line is {slope1}')
    print(f'The slope of the second line is {slope2}')
    
if slope1 == slope2:
    print('The lines are parallel')
elif slope1*slope2 == -1:
    print('The lines are perpendicular')
else:
    print('The lines are neither parallel nor perpendicular')