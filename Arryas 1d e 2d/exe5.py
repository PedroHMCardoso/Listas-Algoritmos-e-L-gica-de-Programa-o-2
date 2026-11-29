import numpy as np
def main():

    notas = np.array([5.5, 8.0, 4.5, 9.0, 6.5])
    notas = np.insert(notas, 2, 7.0)
    print(notas)

    notas[notas < 6.0] = 6.0
    print(notas)

    notas = np.delete(notas, 4)
    print(notas)


main()