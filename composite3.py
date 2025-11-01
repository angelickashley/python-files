x = float(input('Enter an integer value for x: '))
function1 = x-2
function2 = function1**2
answer = function2+1
answer = format(answer,'.0f')
print()
print(f'h(g(f(x))) = {answer}')