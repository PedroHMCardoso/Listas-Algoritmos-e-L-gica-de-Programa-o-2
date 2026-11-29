def bateu(obs, j):
    colisoes = 0
    j_x, j_y, j_r = j

    for obs_x, obs_y, obs_r in obs:
        distancia = abs(j_x - obs_x) + abs(j_y - obs_y)
        s_raio = (j_r + obs_r)

        if distancia < s_raio:
            colisoes = colisoes + 1

    if colisoes > 0:
        return True, colisoes
    else:
        return False, colisoes


def main():
    obstaculo = [(1, 1, 1), (2, 2, 1), (3, 3, 1)]
    jogador = (2, 2, 1)

    colidiu, num_colisoes = bateu(obstaculo, jogador)

    if colidiu:
        print(f"Impacto Detectado!\nO jogador colidiu com {num_colisoes} obstáculo(s).")
    else:
        print("Caminho Livre!\nO jogador não colidiu com nenhum obstáculo.")

main()