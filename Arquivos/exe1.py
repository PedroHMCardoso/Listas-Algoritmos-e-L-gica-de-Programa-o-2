def criar_arquivos():

    with open('clientes.txt', 'w') as clientes:
        clientes.write('Cod_Cli,Nome,Endereco,Fone\n')

        clientes.write('1,Pedro Henrique,Rua A,123456789\n')
        clientes.write('2,Gustavo Moraes,Rua B,987654321\n')

    with open('recebimentos.txt', 'w') as recebimentos:
        recebimentos.write('Num_doc,Valor_doc,Data_Emissao,Data_Vencimento,Cod_Cli\n')

        recebimentos.write('1001,1500.00,2026-11-29,2026-11-30,1\n')
        recebimentos.write('1002,2000.00,2026-11-28,2026-11-29,2\n')


def main():
    criar_arquivos()

main()