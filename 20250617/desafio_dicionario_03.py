alunos = {
}
media=0
for j in range (1,4):
    aluno=input("Digite o nome do aluno:")
    notas=float(input("Digite a nota do aluno:"))
    alunos[aluno] = notas
    media += notas
print(f"A média da turma é de: {media/3} ")
print(alunos)