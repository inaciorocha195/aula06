#dará a oportunidade do usuário colocar quantos numeros quer na lista

numeros = []
qtde = int(input('Quer testar quantos números? '))
for i in range(qtde):
    numero = int(input(f'Digite o {i+1}º número: '))     #vai colocar número por número e colocar na lista
    numeros.append(numero) #vai guardando por vez e colocando dentro da lista
print(f'Números Digitados: {numeros}')
print(f'Maior número digitado na lista: {max(numeros)}')  #vai identificar o maior número na lista
print(f'Menor número digitado na lista: {min(numeros)}')
print(f'Soma dos números dessa lista: {sum(numeros)}')
print(f'Quantidade de números dessa lista: {len(numeros)}') #vai devolver o tamanho da lista = quantidade
#após intervalo
print(f'Números em ordem crescente: {numeros}')
numeros.sort(reverse=True) #decrescente
print(f'Números em ordem decrescente: {numeros}')