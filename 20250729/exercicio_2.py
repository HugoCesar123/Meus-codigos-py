pasta = "Nome.txt"
print("Esses são os nomes que estão na lista nome.txt:   \n ")
with open(pasta, "r") as arquivos:
    conteudo = arquivos.read()
    print(conteudo)