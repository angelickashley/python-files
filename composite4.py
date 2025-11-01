x = float(input('Enter an integer value for x: '))
function1 = (2*x)+3
answer = (function1-3)//2
answer = format(answer,'.0f')
print()
print(f'f(g(x)) = {answer}')
function2 = (x-3)//2
answer2 = (2*function2)+3
answer2 = format(answer2,'.0f')
print()
print(f'g(f(x)) = {answer2}')

if answer == answer2:
    print('it is an inverse function')
else:
    print('this is not an inverse function')