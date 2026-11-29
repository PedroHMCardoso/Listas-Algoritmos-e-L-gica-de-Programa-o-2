import numpy as np

def main ():

    matriz = np.random.randint(10, 100, size=(4, 4))

    soma = matriz.sum(axis=1)

    print("Matriz:")
    print(matriz)
    print("Soma das linhas:")
    print(soma)

    media = matriz.mean(axis=0)
    print("Média das colunas:")
    print(media)


    r_matriz = matriz.reshape(2, 8)

    print("Matriz redimensionada:")
    print(r_matriz)

main()