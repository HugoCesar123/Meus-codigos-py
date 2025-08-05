nome_do_arquivo = "nomes3.txt"

with open(nome_do_arquivo, "w") as arquivo:
    for i in range(3):
        nome = input("Digite seu nome")
        arquivo.write(f"{nome} nome:{nome}")
        print("Adicionamos seu nome a lista")

with open(nome_do_arquivo, "r") as arquivo:
    conteudo = arquivo.read()
    print("Conteudo do arquivo nomes.txt")
    print(conteudo)