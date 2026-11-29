catalogo = [
    ("Hot Wheels: AcceLeracers - Ignition", 2005, "Animação", 8.5),
    ("Matrix", 1999, "Ficção Científica", 8.7),
    ("O Exterminador do Futuro 2", 1991, "Ação", 8.6),
    ("De Volta para o Futuro", 1985, "Ficção Científica", 8.5),
    ("O Poderoso Chefão", 1972, "Drama", 9.2),
    ("Shrek 2", 2004, "Animação", 7.4),
    ("A Viagem de Chihiro", 2001, "Animação", 8.6),
    ("Jurassic Park", 1993, "Ficção Científica", 8.2)
]


def filtrar_filmes(catalogo, genero, nota_corte):
    menor_ano = float('inf')
    mais_antigo = None
    filmes_filtrados = []
    for titulo, ano_lançamento, genero_filme, nota in catalogo:
        if genero_filme.lower() == genero.lower() and nota >= nota_corte:
            filmes_filtrados.append(titulo)
            if ano_lançamento < menor_ano:
                menor_ano = ano_lançamento
                mais_antigo = (titulo, ano_lançamento)

    
    return filmes_filtrados, mais_antigo

def main():

    nota = float(input("Digite a nota de corte: "))
    genero_escolhido = input("Digite o gênero do filme: ").lower()

    filmes_filtrados, mais_antigo = filtrar_filmes(catalogo, genero_escolhido, nota)
    print(f"Filmes do gênero '{genero_escolhido}' com nota maior ou igual a {nota}:")
    print(filmes_filtrados)
    print(f"Filme mais antigo do gênero '{genero_escolhido}' com nota maior ou igual a {nota}: {mais_antigo}")




main()