idade = int(input('Digite sua idade: '))
emancipada = input('voce é emancipado? s/n: ')

if idade >= 18:
    print('Voce pode dirigir')
elif emancipada == 's':
    print('voce nao tem 18 mas pode dirigir')
else:
    print('voce nao pode dirigir')
