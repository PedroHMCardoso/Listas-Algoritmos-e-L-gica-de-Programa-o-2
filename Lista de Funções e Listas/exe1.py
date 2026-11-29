def media_movel(lista, k):
    if k <= 0 or k > len(lista):
        return "O tamanho da janela deve ser maior que 0 e menor ou igual ao tamanho da lista."
    
    medias = []
    for i in range(len(lista) - k + 1):
        sublista = lista[i:i+k]
        media = sum(sublista) / k
        medias.append(media)
    
    return medias

def main():
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    k = 3
    resultado = media_movel(numeros, k)
    print(f"Médias móveis com janela de tamanho {k}: {resultado}")

main()