# Decodificador de Sinais de Satélite: Um satélite envia pacotes de dados como uma
# lista de bits (0s e 1s). Um pacote de informação válido é sempre sinalizado pelo padrão
# exato de um 1 seguido imediatamente por dois 0s.
# Retorno exigido: O número total de pacotes válidos detectados e uma lista de
# índices marcando onde cada pacote válido começa.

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