print('''
[1] CRIANCA
[2] ADOLESCENTE
[3] ADULTO''')

opcao = int(input('Informe a opção:'))

match opcao:
    case 1:
        print('Criança')
    case 2:
        print('Adoslecente')
    case 3:
        print('Adulto')
    case _:
        print('Opção inválida')