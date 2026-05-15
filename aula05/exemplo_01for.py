#numero = int(input('Informe o número: '))

#dobro = numero * 2
#triplo = numero * 3
#quadrado = numero ** 2

for i in range(5):
    numero = (int(input('\nDigite um número: ')))
    dobro = numero * 2
    triplo = numero * 3
    quadrado = numero ** 2
    print(f'\nRepetição {i+1}')
    print(f'\nO dobro de {numero} é {dobro}')
    print(f'O triplo de {numero} é {triplo}')
    print(f'O quadrado de {numero} é {quadrado}')