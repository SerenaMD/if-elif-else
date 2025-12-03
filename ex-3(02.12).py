usuarioCorreto = 'Admin'
senhaCorreta = 'admin'
tentativas = 0

while tentativas <=5:
    usuario = input('digite o usuario: ')
    senha = input('digite a senha: ')
    if usuario == usuarioCorreto and senha == senhaCorreta:
        print('bem vindo admin!')
        break

    else:
        print('usuario ou senha incorreta, digite novamente \n')

else:
    print('usuario bloqueado')
    break
