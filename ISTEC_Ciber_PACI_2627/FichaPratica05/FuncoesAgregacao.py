from itertools import count

print("=========== Funções de Agregação ===========")

# Declarar a lista (vazia)
comissoes = []

# Declarar variável
totalAnual = 0

# Preencher uma lista com 12 elementos (0 - 11)
for i in range(0, 12):
    print(f"Insira comissões do mês: ", end="")
    comissaoMensal = float(input())
    comissoes.append(comissaoMensal)

soma = sum(comissoes)
maior = max(comissoes)
menor = min(comissoes)
contagem = len(comissoes)

print(f"Soma: {soma}")
print(f"Maior elemento: {maior}")
print(f"Menor elemento: {menor}")
print(f"Número elementos: {contagem}")