def recibo(compras):
    total_compra =  0
    maior_valor = 0
    mais_caro = ()

    for cod_prod, qtd, valor in compras:
        valor_produto = qtd * valor
        total_compra = total_compra + valor_produto

        if valor_produto > maior_valor:
            maior_valor = valor_produto
            mais_caro = (cod_prod, valor_produto)

    return total_compra, mais_caro


def main():
    carrinho = [
        (1, 2, 10.69),  
        (2, 1, 20.87),  
        (3, 5, 5.99)    
    ]

    total, mais_caro = recibo(carrinho)
    print(f"Total da compra: R$ {total:.2f}")
    print(f"Produto mais caro: Código {mais_caro[0]}, Valor R$ {mais_caro[1]:.2f}")

main()