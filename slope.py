x_1 = float(input('Enter x1: '))
y_1 = float(input('Enter y1: '))
x_2 = float(input('Enter x2: '))
y_2 = float(input('Enter y1: '))

if x_1 == x_2:
    print('The line is verticel, and the slope is undefined')
else:
    m = (y_2-y_1)/(x_2-x_1)
    print(f'The slope of this line is {m}')