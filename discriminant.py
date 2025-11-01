a = float(input('enter coefficient:'))
b = float(input('enter coefficient: '))
c = float(input('enter coefficient: '))

if -10<=a <=10 and -10 <= b <= 10 and -10 <= c <= 10:
    if a == 0:
        continue
    else:
        print('Invalid Input')
if discriminant > 0:
    r1 = (-b + dicriminant**0.5)/(2*a)