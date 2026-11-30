print("=========== Ficha 05 | Exercício 03 ===========")

# Declarar a lista (vazia)
lista = []

# Preencher uma lista com 10 elementos (0 - 9)
for i in range(0, 10):
    print(f"Insira um número na lista[{i}]: ", end="")
    numero = int(input())
    lista.append(numero)

maior = lista[0]

for i in range(0, 10):
    if (lista[i] > maior):
        maior = lista[i]

print(f"Maior elemento: {maior}")
