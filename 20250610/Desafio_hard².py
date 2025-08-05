numero = int(input("Digite um numero de 1 a 10 para treinar a tabuada:"))
acerto=0
erro=0
print(f"tabuada do {numero}")
for i in range (1,11):
    pergunta = int(input(f"{i} x {numero} = "))
    if pergunta == i*numero:
        print("Parabens você acertou, continue assim!")
        acerto+=1
    else:
        print(f"Errou a respota certa é: {i*numero}, tente novamente. Não desista!")
        erro+=1
print(f"Você teve um total de {acerto} acertos, e um total de {erro} erros")