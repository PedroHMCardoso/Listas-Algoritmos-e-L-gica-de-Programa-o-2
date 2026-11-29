n1 = 40
n2 = 32

def MDC(a, b):
    if a % b == 0:
        return b

    return MDC(b, a % b)

r = MDC(n1, n2)
print(r)