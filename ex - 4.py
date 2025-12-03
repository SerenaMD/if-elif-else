compra = float(input('digite o valor da sua compra: '))

if compra > 100.00:
    desconto = compra * 0.1
    descontado = compra - desconto
    print('seu desconto é de: ',desconto,'\nvalor final da compra: ',descontado)

else:
    print('sua compra e abaixo do valor')