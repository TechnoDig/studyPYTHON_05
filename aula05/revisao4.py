valor = float(input('Informe o valor: '))
print('''
FORMAS DE PAGAMENTO:
[1] - PIX (12% de desconto)
[2] - DÉBITO(8% de desconto)
[3] - CRÉDITO(5% de desconto)
[4] - DINHEIRO(15% de desconto)
 ''')

opcao = int(input('\nInforme a opção: '))
desconto = 0
match opcao:
    case 1:
        print('Pagamento selecionado: PIX')
        desconto = valor * 0.12
    case 2:
        print('Pagamento selecionado: DÉBITO')
        desconto = valor * 0.8
    case 3:
        print('Pagamento selecionado: CRÉDITO')
        desconto = valor * 0.5
    case 4:
        print('Pagamento selecionado: DINHEIRO')
        desconto = valor * 0.15
    case _:
        print('Opção inválida')
    
#if desconto != 0: | # != significa diferente
# if operacao == True:
if opcao in [1, 2, 3, 4]:
    valor_final = valor - desconto
    print(f'Preço normal R$: {valor}\nValor do desconto R$: {desconto:.2f}\nTotal à pagar R$: {valor_final}')
else:
    print('Escolha uma opção válida')