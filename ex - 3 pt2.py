pessoas = int(input('quantas pessoas estarao ospedadas?: '))
criancas = input('tem crinças na ospedagem?\n s/n: ')

if pessoas >2 or criancas == 's':
    print('Reserva do quarto familia feita com sucesso!')
else:
    print('sinto muito mas você não possue os requisitos obrigatorios para a reserva do quarto :(')


