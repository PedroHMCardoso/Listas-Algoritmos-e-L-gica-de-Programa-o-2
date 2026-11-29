def main():

    vetor = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(vetor)

    pares = vetor[::2]
    print(pares)

    impares = []
    for num in vetor:
        if num % 2 != 0:
            impares.append(num)
    print(impares)

    vetor_inv = vetor[::-1]
    print(vetor_inv)


main()