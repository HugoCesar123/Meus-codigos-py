lista_contatos={
}
while True:
    nome=input("Digite seu nome (digite fim para sair):")
    if nome== "fim":
        break
    telefone=float(input("Digite o seu numero de telefone:"))
    email=input("Digite o seu email:")
    lista_contatos[nome]=[telefone,email]
for nome,(telefone, email) in lista_contatos.items():
    print(f" Nome:{nome} | Telefone: {telefone} | Email: {email} .")