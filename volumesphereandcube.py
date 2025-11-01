side = float(input('enter the cm of the cube: '))
radius = side**3
volume = float(input('enter the radius of the sphere: '))
sphere = ((4/3)*3.14*volume)**3
if radius > sphere:
    print(f'The cube is larger than the sphere by {radius-sphere}cm')
elif sphere > radius:
    print(f'The sphere is larger than the cube by {sphere-radius}cm')
else:
    print('both cube and sphere has the same volume')