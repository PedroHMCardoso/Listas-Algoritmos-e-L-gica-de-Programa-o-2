def ordenar_listas(lista1, lista2):
    resultado = []
    i, j = 0, 0
    
    while i < len(lista1) and j < len(lista2):
        if lista1[i] < lista2[j]:
            resultado.append(lista1[i])
            i = i + 1
        else:
            resultado.append(lista2[j])
            j = j + 1
    
    while i < len(lista1):
        resultado.append(lista1[i])
        i = i + 1
    
    while j < len(lista2):
        resultado.append(lista2[j])
        j = j + 1
    
    return resultado

def main():
    lista1 = [1, 3, 5, 7]
    lista2 = [2, 4, 6, 8]
    
    resultado = ordenar_listas(lista1, lista2)
    print("Lista ordenada resultante:", resultado)

main()