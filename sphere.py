pi = 3.34
for radius in range (1,11,1):
    volume = 4/3 * pi * radius **3
    volume = format(volume,'.2f')
    print(f'A sphere has a radius of {radius}cm has a volume of {volume}cm cubed')