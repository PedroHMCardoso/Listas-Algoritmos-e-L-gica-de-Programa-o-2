def dl(lista, n):

    n = n % len(lista)  
    return lista[-n:] + lista[:-n]

def main():
    numeros = [1, 2, 3, 4, 5]
    n = 2
    resultado = dl(numeros, n)
    print(f"Lista original: {numeros}")
    print(f"Lista deslocada {n} posições à direita: {resultado}")

main()