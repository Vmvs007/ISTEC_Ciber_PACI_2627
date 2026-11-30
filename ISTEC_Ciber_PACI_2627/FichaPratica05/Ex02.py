print("=========== Ficha 05 | Exercício 02 ===========")

# Declarar a lista (vazia)
comissoes = []

# Declarar variável
totalAnual = 0

# Preencher uma lista com 12 elementos (0 - 11)
for i in range(0, 12):
    print(f"Insira comissões do mês: ", end="")
    comissaoMensal = float(input())
    comissoes.append(comissaoMensal)

# Calcular o total
for i in range(0, 12):
    totalAnual += comissoes[i] # totalAnual = totalAnual + comissoes[i]

print(f"Total Anual: {totalAnual} €")
