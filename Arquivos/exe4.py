def excluir_cliente():
    Cod_Cli = input("Digite o código do cliente que deseja excluir: ")
    with open("clientes.txt", "r") as clientes:
        linhas = clientes.readlines()
        clientes_restantes = [linhas[0]]

        for linha in linhas[1:]:
            dados_cliente = linha.strip().split(",")

            if dados_cliente[0] != Cod_Cli:
                clientes_restantes.append(linha)

            elif dados_cliente[0] == Cod_Cli:
                encontrado = True

    with open("clientes.txt", "w") as clientes:
        clientes.writelines(clientes_restantes)

    with open("recebimentos.txt", "r") as recebimentos:
            linhas = recebimentos.readlines()
            recebimentos_restantes = [linhas[0]]
    
            for linha in linhas[1:]:
                dados_recebimento = linha.strip().split(",")
    
                if dados_recebimento[4] != Cod_Cli:
                    recebimentos_restantes.append(linha)
    
                elif dados_recebimento[4] == Cod_Cli:
                    encontrado = True

    with open("recebimentos.txt", "w") as recebimentos:
        recebimentos.writelines(recebimentos_restantes)

def main():
    excluir_cliente()

main()