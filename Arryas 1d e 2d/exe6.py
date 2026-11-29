def main ():

    matriz = []

    for i in range(3):
        linha = []
        for j in range(3):
            n = int(input(f"Digite o valor para a posição [{i}][{j}]: "))
            linha.append(n)
        matriz.append(linha)

    for linha in matriz:
        for elemento in linha:
            print(elemento, end="\t")
        print()

    diagonal_principal = []
    for i in range(len(linha)):
        for j in range(len(linha)):
            if i == j:
                diagonal_principal.append(matriz[i][j])

    print("Diagonal principal:", diagonal_principal)

    diagonal_secundaria = []
    for i in range(len(linha)):
        for j in range(len(linha)):
            if i + j == 2:
                diagonal_secundaria.append(matriz[i][j])

    print("Diagonal secundária:", diagonal_secundaria)


main()