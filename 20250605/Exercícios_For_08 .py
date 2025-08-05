soma=0
maior=0
menor= 999999
for i in range(7):
    numero = int(input("Escreva um valor"))
    soma += numero
print("O valor maior foi {}".format(maior))
print("O valor menos foi: {}".format(menor))
print("As médias foram: {} ".format(soma/7))