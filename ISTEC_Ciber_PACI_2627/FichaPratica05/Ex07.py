print("=========== Ficha 05 | Exercício 07 ===========")

valores = []

for i in range(10):
    valores.append(int(input("Insira um valor: ")))

maior_par = -1

for valor in valores:
    if valor % 2 == 0:
        if maior_par == -1 or valor > maior_par:
            maior_par = valor

if maior_par == -1:
    print("Não foi inserido nenhum valor par.")
else:
    print("Maior valor par:", maior_par)
