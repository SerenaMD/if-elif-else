print('escolha uma das opções abaixo: \n 1 - soma \n 2 - subtração \n 3 - mutiplicaçao \n ')

opcao = input('escolha a opção desejada: ')

if opcao == '1':
    n1 = int(input('digite um numero: '))
    n2 = int(input('digite outro numero: '))
    print('seu resultado é:',n1 + n2)

elif opcao == '2':
    n1 = int(input('digite um numero: '))
    n2 = int(input('digite outro numero: '))
    print('seu resultado é:',n1 - n2)

elif opcao == '3':
    n1 = int(input('digite um numero: '))
    n2 = int(input('digite outro numero: '))
    print('seu resultado é:',n1 * n2)

else:
    print('opção invalida')