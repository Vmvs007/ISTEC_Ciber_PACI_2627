print("=========== Ficha 05 | Exercício 06 ===========")

# Declarar a lista (vazia)
lista = []

# Preencher uma lista com 10 elementos (0 - 9)
for i in range(0, 5):
    print(f"Insira um número na lista[{i}]: ", end="")
    numero = int(input())
    lista.append(numero)

crescente = True

for i in range(1, 5):
    if (lista[i] <= lista[i - 1]):
        crescente = False

if (crescente):
    print("Crescente")
else:
    print("Não crescente")
