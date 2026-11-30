def alterar_cliente():
    Cod_Cli = input("Digite o código do cliente que deseja alterar: ")
    encontrado = False
    
    with open("clientes.txt", "r") as clientes:
        linhas = clientes.readlines()
        clientes_alterados = [linhas[0]]

        for linha in linhas[1:]:
            dados_cliente = linha.strip().split(",")

            if dados_cliente[0] == Cod_Cli:
                encontrado = True
                print("Cliente encontrado. Digite os novos dados:")
                novo_nome = input("Novo nome: ")
                novo_endereco = input("Novo endereço: ")
                novo_telefone = input("Novo telefone: ")
                clientes_alterados.append(f"{Cod_Cli},{novo_nome},{novo_endereco},{novo_telefone}\n")
            else:
                clientes_alterados.append(linha)

    with open("clientes.txt", "w") as clientes:
        clientes.writelines(clientes_alterados)

    if not encontrado:
        print("Cliente não encontrado.")

def main():
    alterar_cliente()

main()