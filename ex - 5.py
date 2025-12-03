usuario = input('digite seu usuario: ')
senha = input('digite sua senha: ')

if usuario == 'admin':
    if senha == '1234':
       print('Bem-vindo administrador')
    else:
        print('Senha incorreta')
else:
    print('Voce nao possue acesso')