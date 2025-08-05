nome = input("Qual seu nome?")
nota = int(input("Qual sua nota?"))

if nota >10:
    print("Excelente")
elif nota >=7:
    print("Bom")
elif nota >=5:
    print("Satisfátorio")
elif nota >=3:
    print("Ruim")    
else: 
    print("Reprovado")