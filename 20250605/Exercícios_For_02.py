print("Olá, me ajude a testar esse programa")
frase = input("digite sua frase aqui")
vogal = "a, e, i, o, u"
numero = 0
for contador in frase :
    if contador in vogal:
        numero += 1
print(f"Sua frase tem {numero} vogais")