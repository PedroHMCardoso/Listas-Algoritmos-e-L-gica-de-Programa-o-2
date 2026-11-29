# Dada a lista estática de salários

def main():

    salarios = [2500.0, 3200.0, 1800.0, 4500.0, 2100.0]

# (a) Atualize o salário no índice 2 para 2300.0
    salarios[2] = 2300.0

# (b) Peça ao usuário um valor de salário para buscar e verificar se existe na lista usando o operador `in`
    busca = float(input("Digite o salário que deseja buscar: "))
    for salario in salarios:
        if salario == busca:
            print(f"Salário {busca} encontrado na lista.")
            
# (c) Se existir, remova-o usando `.remove()
            salarios.remove(salario)
            break
    else:
        print(f"Salário {busca} não encontrado na lista.")

# (d) Extraia e remova o último elemento da lista utilizando `.pop()` e exiba o elemento removido
    removido = salarios.pop()
    print(f"Salário {removido} removido da lista.")

    print(salarios)
main()