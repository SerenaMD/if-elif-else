lado1 = int(input('digite seu lado 1: '))
lado2 = int(input('digite seu lado 2: '))
base = int(input('digite sua base: '))

if lado1 == lado2 == base:
    print(' seu tiangulo e um equilátero')
elif lado1 == lado2:
    print('seu triangulo e iséceles')
elif lado1 == base:
    print('seu triangulo iséceles')
elif lado2 == base:
    print('seu triangulo iséceles')

else:
    print('seu triangulo e um escaleno')
