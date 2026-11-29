def apuracao(votos):
    candidatos = {}
    total_votos = 0
    votos_branco = 0

    for voto in votos:
        if voto == 0:
            votos_branco = votos_branco + 1
        else:
            candidatos[voto] = candidatos.get(voto, 0) + 1

        total_votos = total_votos + 1

    percentual_branco = (votos_branco / total_votos) * 100

    resultados = [[id, votos] for id, votos in candidatos.items()]

    vencedor = max(candidatos, key=candidatos.get) if candidatos else None

    return resultados, vencedor, percentual_branco

def main():
    votos = [1, 2, 1, 0, 3, 2, 1, 0, 3, 3, 2, 1, 0]
    resultados, vencedor, percentual_branco = apuracao(votos)

    print("Resultados da eleição:")

    for id_candidato, total_votos in resultados:
        print(f"Candidato {id_candidato}: {total_votos} votos")

    print("Candidato vencedor:", vencedor)
    print(f"Percentual de votos em branco: {percentual_branco:.2f}%")

main()