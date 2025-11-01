x1 = float(input('Enter x1: '))
y1 = float(input('Enter y1: '))
x2 = float(input('Enter x2: '))
y2 = float(input('Enter y2: '))

slope = (y2-y1)/(x2-x1)
slope = format(slope,'0.2f')
distance = ((x2-x1)**2 + (y2-y1)**2)**0.5
distance = format(distance,'0.2f')

print(f'The slope of the line is {slope} and the distance of the two points is {distance}')