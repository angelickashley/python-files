def isDivisible(x,y):
    if x%y== 0:
        print(f'True, {x} is divisible by {y}')
    else:
        print(f'False, {x} is not divisible by {y}')
print()

x = int(input('Enter x input: '))
y = int(input('Enter y input: '))

isDivisible(x,y)