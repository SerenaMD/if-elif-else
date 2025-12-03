numero = int(input('digite o numero que desejas saber a tabuada: '))
resultado = 0

for N in range(1,11):
    resultado = numero  * N
    print(numero,'X',N,'=',resultado)

