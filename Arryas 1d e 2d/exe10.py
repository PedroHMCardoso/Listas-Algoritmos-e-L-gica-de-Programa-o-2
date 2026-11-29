import numpy as np
def main():

    notas = np.array([
        [5.0, 7.5, 6.0], 
        [8.0, 9.0, 4.0], 
        [3.5, 5.0, 6.5], 
        [7.0, 6.0, 8.5]
    ])

    media = notas.mean(axis=1)
    print("Média das notas de cada aluno:")
    print(media)

    med = notas.mean(axis=0)
    maior_local = np.argmax(med)
    print("Média das notas de cada disciplina:")
    print(med[maior_local])

    notas[notas < 6.0] = 6.0
    print(notas)

    novas_notas = np.delete(notas, 2, axis=1)
    print(novas_notas)


main()