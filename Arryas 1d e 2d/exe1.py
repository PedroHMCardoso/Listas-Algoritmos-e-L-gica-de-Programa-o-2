# Escreva um programa em Python que solicite ao usuário a quantidade N de números
# inteiros que deseja cadastrar. Construa uma lista vazia e preencha-a dinamicamente em
# tempo de execução utilizando o método append(). Em seguida, percorra a lista e exiba: 

def main():

    n = int(input("Quantos números inteiros deseja cadastrar?  "))
    lista = []
    for i in range(n):
        num = int(input("Digite um número inteiro a ser cadastrado: "))
        lista.append(num)
    print(f"A lista de números cadastrados é: {lista}")

# (a) o maior e o menor valor digitados
    maior = max(lista)
    menor = min(lista)

    print(f"O maior número da lista é: {maior}")
    print(f"O menor número da lista é: {menor}")


# (b) a média aritmética dos elementos
    media = sum(lista) / len(lista)
    print(f"A média dos números da lista é: {media}")

# (c) a quantidade de números pares
    pares = 0
    for num in lista:
        if num % 2 == 0:
            pares = pares + 1

    print(f"A quantidade de números pares na lista é: {pares}")


main()