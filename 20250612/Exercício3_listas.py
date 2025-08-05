lista = []
while True:
    numero = int(input("Escreva um numero inteiro (Digite 0 para sair)"))
    if numero == 0:
        break
    lista.append(numero)
lista1 = []
lista2 = []
for i in lista:
    if lista.count(i)>1:
        lista1.append(i)
    else:
        lista2.append(i)
lista.sort()
lista1.sort()
lista2.sort()
print(f"A lista em ordem e essa {lista}")
print(f"Lista de numeros repetidos {lista1}")
print(f"A lista de numeros sem repetição {lista2}")