def cadastro():
    cod_cli = input("Digite o código do cliente: ")
    nome = input("Digite o nome do cliente: ")
    endereco = input("Digite o endereço do cliente: ")
    fone = input("Digite o telefone do cliente: ")

    with open("clientes.txt", "a") as clientes:
        clientes.write(f"{cod_cli},{nome},{endereco},{fone}\n")

def main():
    cadastro()

main()