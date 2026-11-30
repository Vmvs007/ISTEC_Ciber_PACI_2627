usernames = ["quim", "ze", "tone", "admin"]
passwords = ["123456", "pass", "tone123", "root"]

opcao = -1

usernameInput = input("Username: ")
passwordInput = input("Password: ")

indiceUsername = -1

for i in range(0, len(usernames)):
    if usernames[i] == usernameInput:
        indiceUsername = i

if indiceUsername != -1 and passwordInput == passwords[indiceUsername]:
    print("Login efetuado")

    while opcao != 0:
        print("============== Programa Top ==============")
        print("1. Consultar Vendas")
        print("2. Despedir funcionários")
        print("3. Contratar funcionários")
        print("4. Ativar promoções")
        print("0. Sair")

        opcao = int(input("Opção: "))

else:
    print("Credenciais inválidas")
