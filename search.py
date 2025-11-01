numbers = [45,68,12,31,36]

search = int(input('Enter a number to search: '))
if search in numbers:
    print(f'The number {search} is in the list')
else:
    print(f'The number {search} is not in the list')