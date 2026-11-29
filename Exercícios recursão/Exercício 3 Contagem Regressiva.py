n = 10

def cont(n):
    if n == 0:
        return 0

    print(n)
    cont(n - 1)

cont(n)