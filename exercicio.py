nome = input('Ola digite seu nome completo: ')
idade = int(input('Digite sua idade: '))
cpf = input('Agora digitar CPF: ')

espaco = nome.find(' ')

print('Ola',nome.capitalize()[0:espaco])

print('Do CPF:',cpf.replace('.','').replace('-',''))

print(type(nome))
print(type(idade))
print(type(cpf))




