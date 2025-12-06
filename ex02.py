i = 1
while i <= 3:
    print(f'----Funcionário {i}----')
    nome = input('Nome: ')
    salario = float(input('Salário: '))
    if salario > 3000:
        desconto = salario * 0.11
    else:
        desconto = salario * 0.09
    salarioFinal = salario - desconto
    print('\n--Resultado--\n')
    print(f'Nome: {nome}')
    print(f'Salário: {salario:.2f}')
    print(f'Desconto: {desconto:.2f}')
    print(f'Salário Final: {salarioFinal:.2f}')
    i = i + 1
    

    