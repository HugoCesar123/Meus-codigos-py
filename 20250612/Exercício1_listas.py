menor = 9999999999999999999999999999999999
maior = 0
mult = 1
soma = 0
lista = []
while True :
    num = int(input("Digite um numero (digite o 0 para sair)"))
    soma += num
    if num == 0:
        break
    mult *=  num
    lista.append(num)
    if num <menor:
        menor = num
    if num > maior:
        maior = num


print(lista)
print(f'O menor numero dessa lista é {menor}')
print(f'O maior numero dessa lista é {maior}')    
print(f'A soma desses numeros é {soma}')
print(f'A multiplicação desses numeros é {mult}')  

              