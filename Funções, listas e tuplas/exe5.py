def processar_imagem(pixels):
    nova_imagem = []
    contador_pretos = 0

    for r, g, b in pixels:
        media = (r + g + b) // 3
        nova_imagem.append(media)

        if (r, g, b) == (0, 0, 0):
            contador_pretos += 1

    return nova_imagem, contador_pretos

def main():
    pixels = [
        (0, 0, 0),
        (255, 255, 255),
        (128, 128, 128),
        (0, 0, 0),
        (100, 150, 200)
    ]

    nova_imagem, contador_pretos = processar_imagem(pixels)

    print("Nova imagem processada (média dos pixels):", nova_imagem)
    print(f"Quantidade de pixels puramente pretos encontrados: {contador_pretos}")

main()