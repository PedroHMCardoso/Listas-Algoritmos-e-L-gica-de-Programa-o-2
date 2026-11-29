# Controle de Qualidade Agrícola: Uma fazenda colhe maçãs e as classifica pelo peso
# (em gramas). Você receberá a lista de pesos, o peso mínimo para exportação e o peso
# máximo.
# Retorno exigido: Uma lista contendo os pesos aprovados, uma segunda lista com
# os pesos descartados, e a porcentagem de perda da safra (número float).

def ctrl_qld(p, p_mn, p_mx):
    aprovados = []
    descartados = []
    
    for peso in p:
        if p_mn <= peso <= p_mx:
            aprovados.append(peso)
        else:
            descartados.append(peso)

    pd = float((len(descartados) / len(p)) * 100)

    return aprovados, descartados, pd

def main():
    pesos = [150, 200, 250, 300, 350, 400, 450]
    peso_minimo = 200
    peso_maximo = 400

    aprovados, descartados, perda = ctrl_qld(pesos, peso_minimo, peso_maximo)

    print("Pesos aprovados: ", aprovados)
    print("Pesos descartados: ", descartados)
    print(f"Porcentagem de perda da safra: {perda:.2f}%")

main()