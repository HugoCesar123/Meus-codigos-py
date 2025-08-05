lista = "20250729\\Lista.txt"
while True:
    alunos = input("Qual nome do aluno?")
    if (alunos=="sair"):
        break
    nota = float(input("Qual a nota do aluno?"))
    with open(lista, "a") as arquivo:
     arquivo.write(f"{alunos} = {nota}\n")
     print("Adicione seu nome e nota a lista")

