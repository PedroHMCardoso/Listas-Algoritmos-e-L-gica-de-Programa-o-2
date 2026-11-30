def arquivo():
    try:
        with open("produtos.csv", "r"):
            pass

    except FileNotFoundError:
        with open("produtos.csv", "w") as produtos:
            produtos.write("codigo, descricao, preco\n")

def cadastrar():
    cod = input("Digite o código do produto: ").strip()
    existe = False

    with open("produtos.csv", "r") as produtos:
        for linha in produtos.readlines()[1:]:
            dados = linha.strip().split(",")

            if cod == dados[0]:
                existe = True
                break
    if existe:
        print("Já existe um produto com esse código. Cadastro não realizado.")
        return

    descricao = input("Digite a descrição do produto: ").strip()
    preco = float(input("Digite o preço do produto: "))

    with open("produtos.csv", "a") as produtos:
        produtos.write(f"{cod}, {descricao}, {preco}\n")
        print("Produto cadastrado com sucesso!")

def procurar():
    cod = input("Digite o código do produto que deseja procurar: ").strip()
    encontrado = False

    with open("produtos.csv", "r") as produtos:
        for linha in produtos.readlines()[1:]:
            dados = linha.strip().split(",")

            if cod == dados[0]:
                print(f"Código: {dados[0]}, Descrição: {dados[1]}, Preço: {dados[2]}")
                encontrado = True
                break

    if not encontrado:
        print("Produto não encontrado.")

def atualizar():
    cod = input("Digite o código do produto que deseja atualizar: ").strip()
    encontrado = False

    with open("produtos.csv", "r") as produtos:
        linhas = produtos.readlines()

    atualizados = [linhas[0]]

    for linha in linhas[1:]:
        dados = linha.strip().split(",")

        if cod == dados[0]:
            encontrado = True
            descricao = input("Digite a nova descrição do produto: ").strip()
            preco = float(input("Digite o novo preço do produto: "))
            atualizados.append(f"{cod}, {descricao}, {preco}\n")
        else:
            atualizados.append(linha)

    if encontrado:
        with open("produtos.csv", "w") as produtos:
            produtos.writelines(atualizados)
        print("Produto atualizado com sucesso!")
    else:
        print("Produto não encontrado.")

def remover():
    cod = input("Digite o código do produto que deseja remover: ").strip()
    encontrado = False

    with open("produtos.csv", "r") as produtos:
        linhas = produtos.readlines()

    removidos = [linhas[0]]

    for linha in linhas[1:]:
        dados = linha.strip().split(",")
        if dados[0] == cod:
            encontrado = True
        else:
            removidos.append(linha)

    if encontrado:
        with open("produtos.csv", "w") as produtos:
            produtos.writelines(removidos)
        print("Produto removido com sucesso!")
    else:
        print("Produto não encontrado.")

def main():
    arquivo()

    while True:
        print("\nMenu de Controle de Estoque")
        print("1. Cadastrar Produto")
        print("2. Procurar Produto")
        print("3. Atualizar Produto")
        print("4. Remover Produto")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        match opcao:
            case "1":
                cadastrar()
            case "2":
                procurar()
            case "3":
                atualizar()
            case "4":
                remover()
            case "5":
                print("Saindo do programa...")
                break

main()