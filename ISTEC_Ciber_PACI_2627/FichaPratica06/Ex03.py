tradutor = {
    "dog": "cachorro",
    "cat": "gato",
    "house": "casa",
    "car": "carro"
}

while (True):
    palavraTraduzir = input("\nPalavra em inglês para traduzir (0 para sair): ")

    if (palavraTraduzir == "0"):
        break

    if palavraTraduzir in tradutor:
        print(f"Tradução em PT: {tradutor[palavraTraduzir]}")
    else:
        print("Tradução em PT não reconhecida")
