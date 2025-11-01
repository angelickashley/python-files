x_1 = int(input('Enter x1: '))
y_1 = int(input('Enter y1: '))
x_2 = int(input('Enter x2: '))
y_2 = int(input('Enter y1: '))

x_3 = (x_1+x_2)/2
x_3 = format(x_3,'.0f')
y_3 = (y_1+y_2)/2
y_3 = format(y_3,'.0f')

variable = print(f'The midpoints are {x_3},{y_3}')
v = yes

if v == 'yes':
    v = print('Do you want to continue?: ')
    x_1 = int(input('Enter x1: '))
    y_1 = int(input('Enter y1: '))
    x_2 = int(input('Enter x2: '))
    y_2 = int(input('Enter y1: '))
    x_3 = (x_1+x_2)/2
    x_3 = format(x_3,'.0f')
    y_3 = (y_1+y_2)/2
    y_3 = format(y_3,'.0f')
    variable = print(f'The midpoints are {x_3},{y_3}')
else:
    print('Thank you')