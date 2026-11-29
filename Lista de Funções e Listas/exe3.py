def conc(lista1, lista2):
    resultado = []
    tamanho_minimo = min(len(lista1), len(lista2))
    
    for i in range(tamanho_minimo):
        resultado.append(lista1[i])
        resultado.append(lista2[i])
    
    if len(lista1) > tamanho_minimo:
        resultado.extend(lista1[tamanho_minimo:])
    elif len(lista2) > tamanho_minimo:
        resultado.extend(lista2[tamanho_minimo:])
    
    return resultado

def main():
    lista1 = [1, 3, 5, 7]
    lista2 = [2, 4, 6]
    resultado = conc(lista1, lista2)
    print(f"Lista 1: {lista1}")
    print(f"Lista 2: {lista2}")
    print(f"Lista concatenada alternadamente: {resultado}")

main()