from os import system

system('cls')

nome = input("digite o seu nome completo: ")

print('quantidade de caracteres: ',len(nome))

print('nome em maiusculo: ',nome.upper())

print('nome em minusculo: ',nome.lower())

print('primiera letra maiuscula: ',nome.capitalize())

print('primeira letra de toda palavra maiuscula: ', nome.title())

print('nome sem espaço: ',nome.replace(' ',''))

espaco = nome.find(' ')
print('somente o primeiro nome: ',nome[0:espaco])

print('tem somente letas?',nome.replace(' ','').isalpha())



