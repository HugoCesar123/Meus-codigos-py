print("Olá vamos controlar o consumo do seu reservatório")
altura =float(input("Diga qual a altura do reservatório em centímetros?"))
largura =float(input("Diga a sua largura em centímetros?"))
comprimento =float(input("Diga o seu comprimento em centímetros?"))
litros =float(input("Consumo médio diário?"))
capacidade = (altura * largura * comprimento)/1000
print(f"A capacidade total do seu reservatório em litros é {capacidade}" )
autonomia = (capacidade/litros)
print(f"Autonomia do reservatorio em dias {autonomia}" )
if autonomia < 2 :
    print("Seu consumo é elevado")
elif autonomia >= 2 and autonomia <= 7 :
    print("Seu consumo é moderado")
elif autonomia > 7 :
    print("Seu consumo é reduzido")

