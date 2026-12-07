print("=========== Ficha 05 | Exercício 06 ===========")

# Declarar a lista (vazia)
lista = []

# Preencher uma lista com 10 elementos (0 - 9)
for i in range(0, 5):
    print(f"Insira um número na lista[{i}]: ", end="")
    numero = int(input())
    lista.append(numero)

listaCrescente = lista.copy()
listaCrescente.sort()

print(lista)
print(listaCrescente)

if (lista == listaCrescente):
    print("Crescente")
else:
    print("Decrescente")
