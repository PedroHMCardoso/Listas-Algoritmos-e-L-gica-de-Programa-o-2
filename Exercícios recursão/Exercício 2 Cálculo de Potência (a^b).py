base = 2
expo = 3

def potencia(a, b):
    if b == 0:
        return 1

    return a * potencia(a, b -1)

pot = potencia(base, expo)
print(pot)