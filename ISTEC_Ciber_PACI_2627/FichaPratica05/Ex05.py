lista = []

numero = 0

while numero != -1:
    numero = int(input("Insira um número na lista (-1 para terminar): "))
    lista.append(numero)

# Retira o último elemento da lista (neste caso, será sempre o -1)
lista.pop()

soma = 0
for i in range(0, len(lista)):
    soma += lista[i]

media = soma / len(lista)
print(f"Média: {media}")
