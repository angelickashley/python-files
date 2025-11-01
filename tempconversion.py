#Temperature Conversion

C = 0
F = 0
for C in range(0,105,5):
    F = C*9/5+32
    print(f'{C} degrees Celcius = {F} degrees Fahrenheit')
    C = C+5