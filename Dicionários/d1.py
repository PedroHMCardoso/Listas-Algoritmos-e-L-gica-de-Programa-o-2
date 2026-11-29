def main():

    alunos = {}

    while True:
        print("\n--- SISTEMA DE CADASTRO DE ALUNOS ---")
        print("1. Adicionar Aluno")
        print("2. Remover Aluno")
        print("3. Calcular Média de Todos os Alunos")
        print("4. Identificar Aluno com Maior Média")
        print("5. Exibir Todos os Alunos")
        print("6. Sair")

        opcao = int(input("Escolha uma opção: "))

        match opcao:
            case 1:
                nome = input("Digite o nome do aluno: ").strip().lower()
                if nome in alunos:
                    print("Aluno já cadastrado.")
                else:
                    notas = []
                    for i in range(4):
                        nota = float(input(f"Digite a {i + 1}ª nota do aluno: "))
                        notas.append(nota)
                    alunos[nome] = notas
                    print("Aluno cadastrado com sucesso.")

            case 2:
                nome = input("Digite o nome do aluno a ser removido: ").strip().lower()
                if nome in alunos:
                    del alunos[nome]
                    print("Aluno removido com sucesso.")
                else:
                    print("Aluno não encontrado.")

            case 3:
                if alunos == {}:
                    print("Nenhum aluno cadastrado.")
                else:
                    for nome, notas in alunos.items():
                        media = sum(notas) / len(notas)
                        print(f"Média do aluno {nome.title()}: {media:.2f}")

            case 4:
                if alunos == {}:
                    print("Nenhum aluno cadastrado.")
                else:
                    maior_media = -1
                    melhor_aluno = ""
                    for nome, notas in alunos.items():
                        media = sum(notas) / len(notas)
                        if media > maior_media:
                            maior_media = media
                            melhor_aluno = nome
                    print(f"Aluno com maior média: {melhor_aluno.title()} - Média: {maior_media:.2f}")  

            case 5:
                if alunos == {}:
                    print("Nenhum aluno cadastrado.")
                else:
                    print("Lista de alunos cadastrados:")
                    for nome, notas in alunos.items():
                        media = sum(notas) / len(notas)
                        print(f"Aluno: {nome.title()}, Notas: {notas}, Média: {media:.2f}")

            case 6:
                print("Saindo do sistema...")
                break          

main()