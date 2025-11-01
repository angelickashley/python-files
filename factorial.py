factorial = int(input('Enter any number between 1 and 10: '))

while factorial<1 or factorial>10:
    print('this is not a valid input!')
    factorial = int(input('Enter any number between 1 and 10: '))
if factorial == 1:
    print(f'the factorial of {factorial} is {factorial*1}')
elif factorial == 2:
    print(f'the factorial of {factorial} is {factorial*1}')
elif factorial == 3:
    print(f'the factorial of {factorial} is {factorial*2*1}')
elif factorial == 4:
    print(f'the factorial of {factorial} is {factorial*3*2*1}')
elif factorial == 5:
    print(f'the factorial of {factorial} is {factorial*4*3*2*1}')   
elif factorial == 6:
    print(f'the factorial of {factorial} is {factorial*5*4*3*2*1}')
elif factorial == 7:
    print(f'the factorial of {factorial} is {factorial*6*5*4*3*2*1}')  
elif factorial == 8:
    print(f'the factorial of {factorial} is {factorial*7*6*5*4*3*2*1}')
elif factorial == 9:
    print(f'the factorial of {factorial} is {factorial*8*7*6*5*4*3*2*1}') 
elif factorial == 10:
    print(f'the factorial of {factorial} is {factorial*9*8*7*6*5*4*3*2*1}')