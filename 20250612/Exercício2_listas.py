palavras = []
while True :
    letra = str(input("Digite uma palavra (Digite 0 para sair)"))
    if letra == "0":
        break
    palavras.append(letra)
palavra = input("Qual palavra você deseja contar?")
if palavra in palavras:
    qnt = palavras.count(palavra)
    print(f"A palavra apareceu na lista {qnt} vezes ")
    
