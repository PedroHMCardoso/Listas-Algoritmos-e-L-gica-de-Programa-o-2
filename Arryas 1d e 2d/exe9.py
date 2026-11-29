def main():

    produtos = []
    quantidade = []

    while True:
        print("\n--- CONTROLE DE ESTOQUE ---")
        print("1. Cadastrar Produto")
        print("2. Listar Estoque")
        print("3. Atualizar Quantidade")
        print("4. Excluir Produto")
        print("5. Sair")

        opcao = int(input("Escolha uma opção: "))

        match opcao:
            case 1:
                print("\n--- CADASTRO DE PRODUTO ---")
                nome = input("Digite o nome do produto: ").strip().lower()
                qntd = int(input("Digite a quantidade do produto: "))
                produtos.append(nome)
                quantidade.append(qntd)

            case 2:
                print("\n--- ESTOQUE ---")
                if len(produtos) == 0:
                    print("Nenhum produto cadastrado.")
                else:
                    for i in range(len(produtos)):
                        print(f"{produtos[i]} - Quantidade: {quantidade[i]}")

            case 3:
                print("\n--- ATUALIZAR QUANTIDADE ---")
                nome = input("Digite o nome do produto: ").strip().lower()
                if nome in produtos:
                    indice = produtos.index(nome)
                    nova_qntd = int(input("Digite a nova quantidade: "))
                    quantidade[indice] = nova_qntd
                else:
                    print("Produto não encontrado.")

            case 4:
                print("\n--- EXCLUIR PRODUTO ---")
                nome = input("Digite o nome do produto: ").strip().lower()
                if nome in produtos:
                    indice = produtos.index(nome)
                    produtos.pop(indice)
                    quantidade.pop(indice)
                    print("Produto excluído com sucesso.")
                else:
                    print("Produto não encontrado.")

            case 5:
                print("Saindo do programa...")
                break



main()