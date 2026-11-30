def menu():
    while True:
        print("Menu de Opções:")
        print("1. Criar")
        print("2. Incluir ")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")

        match opcao:
            case "1":
                with open("notas.txt", "w") as notas:
                    notas.write("numero, nome, nota1, nota2\n")

            case "2":
                numero = input("Digite o número: ")
                nome = input("Digite o nome: ")
                nota1 = input("Digite a nota 1: ")
                nota2 = input("Digite a nota 2: ")

                with open("notas.txt", "a") as notas:
                    notas.write(f"{numero}, {nome}, {nota1}, {nota2}\n")

                input("\nPressione ENTER para ver os registros cadastrados...")

                with open("notas.txt", "r") as notas:
                    linhas = notas.readlines()
                    print("\nRegistros cadastrados:")

                    for linha in linhas[1:]:
                        dados = linha.strip().split(",")
                        n1 = float(dados[2])
                        n2 = float(dados[3])
                        media = (n1 + n2) / 2
                        print(f"Número: {dados[0]}, Nome: {dados[1]}, Nota 1: {n1}, Nota 2: {n2}, Média: {media:.2f}")

                with open("notas.txt", "a") as notas:
                    notas.write(f"{numero}, {nome}, {nota1}, {nota2}\n")
                input("\nPressione ENTER para ver os registros cadastrados...")

            case "3":
                print("Saindo do programa.")
                break

            case _:
                print("Opção inválida. Tente novamente.")

def main():
    menu()

main()