def turbulencia(altitudes):
    maior_queda = 0
    houve_turbulencia = False

    for i in range(1, len(altitudes)):
        queda = altitudes[i - 1] - altitudes[i]

        if queda > maior_queda:
            maior_queda = queda

        if queda > 500:
            houve_turbulencia = True

    return houve_turbulencia, maior_queda

def main():
    altitudes = [10001, 9500, 9000, 8500, 8000, 7500, 7000, 6500, 6000, 5500]
    houve_turbulencia, maior_queda = turbulencia(altitudes)

    print("Houve turbulência severa:", houve_turbulencia)
    print("Maior queda registrada em um minuto:", maior_queda)

main()