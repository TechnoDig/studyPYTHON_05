c = 0
while c < 5:
    numero = (int(input('\nDigite um número: ')))
    dobro = numero * 2
    triplo = numero * 3
    quadrado = numero ** 2
    print(f'\nRepetição {c+1}')
    print(f'\nO dobro de {numero} é {dobro}')
    print(f'O triplo de {numero} é {triplo}')
    print(f'O quadrado de {numero} é {quadrado}')
    
    c = c + 1

# cont = 0
# soma = 0

# while cont < 5:
#     numero = float(input('Informe o número: '))
#     soma = soma + numero # variável acumuladora
#     cont += 1 # cont = cont + 1 
# print(soma)