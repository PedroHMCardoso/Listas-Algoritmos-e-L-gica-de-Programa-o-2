def main():
    def analisar_estufa(dados_sensores):

        maior_temp = float('-inf')
        menor_umidade = float('inf')
        sensores_alerta = []

        for id_sensor, temp, umid in dados_sensores:
            if temp > maior_temp:
                maior_temp = temp
            if umid < menor_umidade:
                menor_umidade = umid

            if temp > 30 or umid < 30:
                sensores_alerta.append(id_sensor)
    
        return sensores_alerta, (maior_temp, menor_umidade)

    dados_estufa = [
        ("S1", 28.5, 50.0),
        ("S2", 38.0, 45.0),  
        ("S3", 30.0, 15.0),  
        ("S4", 22.0, 60.0)
    ]

    sensores_alerta, (maior_temp, menor_umidade) = analisar_estufa(dados_estufa)
    print("--- RELATÓRIO DA ESTUFA ---")
    print(f"Sensores em alerta: {sensores_alerta}")
    print(f"Maior temperatura: {maior_temp}°C")
    print(f"Menor umidade: {menor_umidade}%")



main()