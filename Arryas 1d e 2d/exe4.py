import numpy as np

def main():

    array = np.arange(10, 51, 5)
    print(array)

    array = array ** 2
    print(array)

    array_filtro = array[array > 500]
    print(array_filtro)





main()