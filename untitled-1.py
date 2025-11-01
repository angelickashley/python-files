loop = 'yes'
while loop == 'yes':
    grade = int(input('enter student: '))
    if 0<=grade <=49:
        print('unsatisfactory')
    elif 50<= grade <=64:
        print('pass')
    elif 65<= grade<= 70:
        print('merit')
    elif 80 <= grade <100:
        print('distiction')
    else:
        print('this is an invalid input')
        print()
        print('continue? (yes/no)')