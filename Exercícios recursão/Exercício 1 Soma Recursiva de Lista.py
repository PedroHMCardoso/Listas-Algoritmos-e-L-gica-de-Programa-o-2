lista = [1, 5 ,7 ,0, 9 ,2]

def somaLista(l):
    if len(l) == 0:
        return 0

    return l[0] + somaLista(l[1:])

soma = somaLista(lista)
print(soma)

