def manu(trajetos, limite):
    total = 0
    dia_ultrapassado = -1
    precisa_recolher = False

    for i, quilometragem in enumerate(trajetos):
        total = total + quilometragem
        if total > limite and dia_ultrapassado == -1:
            dia_ultrapassado = i
            precisa_recolher = True

    return total, dia_ultrapassado, precisa_recolher

def main():
    trajetos = [100, 200, 150, 300, 250]
    limite = 800

    total, dia_ultrapassado, precisa_recolher = manu(trajetos, limite)

    print("Quilometragem total acumulada:", total)

    if dia_ultrapassado != -1:
        print("O limite foi ultrapassado no dia:", dia_ultrapassado)

    else:
        print("O limite não foi ultrapassado.")
    print("O ônibus precisa ser recolhido imediatamente:", precisa_recolher)

main()