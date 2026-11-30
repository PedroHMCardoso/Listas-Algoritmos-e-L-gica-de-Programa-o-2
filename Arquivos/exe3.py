def cadastro_recebimento():
    Num_doc = input("Digite o número do documento: ")
    Valor_doc = input("Digite o valor do documento: ")
    Data_Emissao = input("Digite a data de emissão: ")
    Data_Vencimento = input("Digite a data de vencimento: ")
    Cod_Cli = input("Digite o código do cliente: ")

    with open("clientes.txt", "r") as clientes:
        linhas = clientes.readlines()

        encontrado = False
        for linha in linhas[1:]:
            dados = linha.strip().split(",")

            if dados[0] == Cod_Cli:
                encontrado = True
                break

    if encontrado:
        with open("recebimentos.txt", "a") as recebimentos:
            recebimentos.write(f"{Num_doc},{Valor_doc},{Data_Emissao},{Data_Vencimento},{Cod_Cli}\n")
        print("Recebimento cadastrado com sucesso!")
    else:
        print("Cliente não cadastrado. Por favor, cadastre o cliente antes de registrar o recebimento.")

def main():
    cadastro_recebimento()

main()