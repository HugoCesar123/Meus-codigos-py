nome = input("Digite seu nome")
idade = int(input("Digite sua idade"))
if idade >=18:
    tem_carteira = input("Tem carteira? (sim/não)")
    if tem_carteira == "sim":
        tem_veiculo = input("Possui veículo? (sim/não)")
        if tem_veiculo == "sim": 
            print("Pode dirigir")
        else:
            print("Precisa de um veiculo")
    else: 
        print("Precisa tirar a carteira")
else:
    print("Muito jovem para dirigir")
    
 