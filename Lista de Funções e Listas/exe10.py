def validar(sinal):
    pacotes_validos = 0
    indices = []
    
    for i in range(len(sinal) - 2):
        if sinal[i] == 1 and sinal[i + 1] == 0 and sinal[i + 2] == 0:
            pacotes_validos = pacotes_validos + 1
            indices.append(i)
    
    return pacotes_validos, indices

def main():
    sinal = [1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0]
    pacotes_validos, indices = validar(sinal)
    
    print("Número total de pacotes válidos detectados:", pacotes_validos)
    print("Índices onde cada pacote válido começa:", indices)

main()
