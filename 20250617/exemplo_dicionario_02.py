supermercado = {
    "cafe": 15.00,
    "achocolatado": 10.00,
    "pao": 4.00,
    "arroz": 10.00
}
print("**"*30)

for chave, valor in supermercado.items():
    print(f"0 {chave} custa R$ {valor}")