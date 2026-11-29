def ecl(escala):
    cobertura = {}
    
    for medico_id, dias in enumerate(escala):
        for dia in dias:
            if dia not in cobertura:
                cobertura[dia] = []
            cobertura[dia].append(medico_id)
    
    dia_critico = None
    menor_qtd = float('inf')

    for dia, medicos in cobertura.items():
        if len(medicos) <= menor_qtd:
            menor_qtd = len(medicos)
            dia_critico = dia

    medicos_disponiveis = cobertura[dia_critico]
    return dia_critico, medicos_disponiveis

def main():
    escala = [
        [1, 2, 3, 4, 5],
        [2, 3, 4],
        [1, 5],
        [3, 4, 5],
        [1, 2]
    ]
    
    dia_critico, medicos_disponiveis = ecl(escala)
    print(f"Dia crítico: {dia_critico}")
    print(f"Médicos disponíveis: {medicos_disponiveis}")

main()