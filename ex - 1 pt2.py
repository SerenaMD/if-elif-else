nome = input('digite seu nome: ')
idade = int(input('digite sua idade:'))
termos = input('voce aceita os termos?\n s/n: ')

if idade >= 18 and termos == 's':
    print('ola bem vindo ao nosso site!')
else:
    print('ops algo deu errado')