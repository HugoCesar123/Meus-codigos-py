tradução = {
       "cachorro": "dog",
       "gato": "cat",
       "nome": "name",
       "bola": "ball",
       "rato": "mouse"
}
pergunta = str(input("Digite algo para traduzir"))
if pergunta in tradução:
    print(f"A frase {pergunta} em ingles é {tradução[pergunta]}")
else:
    print("Essa palavra nao esta salva aqui")

