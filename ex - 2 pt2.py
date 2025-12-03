vip = input('Ola! voce ja é nosso cliente vip?:\n s/n: ')
valor = float(input('Porfavor inserir valor da compra: '))

if valor >= 200.00 or 'vip':
    desconto = valor * 0.25
    descontado = valor - desconto
    print('seu desconto foi de',desconto,'o valor final é de',descontado,'!')
else:
    ('ops! acho que seu valor esta a baixo do nosso requisito')
