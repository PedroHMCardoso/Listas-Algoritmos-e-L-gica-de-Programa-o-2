def main():

    matriz = [
        [1, 2],
        [3, 4],
        [5, 6]
    ]

    matriz[1][0] = 99

    def transpor_matriz(matriz):
        linhas = len(matriz)
        colunas = len(matriz[0])
        m_transposta = []
        for j in range(colunas):
            linha_t = []
            for i in range(linhas):
                linha_t.append(matriz[i][j])
            m_transposta.append(linha_t)
        return m_transposta


    m_transposta = transpor_matriz(matriz)
    for linha in matriz:
            for elemento in linha:
                print(elemento, end="\t")
            print()
    for linha in m_transposta:
            for elemento in linha:
                print(elemento, end="\t")
            print()



main()