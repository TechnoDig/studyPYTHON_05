print('''
CLASSIFICAÇÃO DE IDADE 
ADULTO: 18 Anos ou mais
ADOLESCENTES: 12 a 17 anos
CRIANÇA 11 ANOS OU MENOS''')

idade = float(input('Informe a idade: '))

match idade:
    case i if 0 <= i <= 12:
        print('Criança')
    case i if 12 <= i < 18:
        print('Adoslecente')
    case i if i >= 18:
        print('Adulto')
    case _:
        print('Opção inválida')