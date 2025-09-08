import math

class Calculos:
    @staticmethod
    def calcular_suma(suma, x):
        return suma + x

    @staticmethod
    def calcular_x(x, y):
        return x + math.pow(y, 2)

def main():
    suma = 0
    x = 20
    y = 40

    suma = Calculos.calcular_suma(suma, x)
    x = Calculos.calcular_x(x, y)

    suma = suma + (x/y)
    print('El valor de la suma es: ', suma)

if __name__ == '__main__':
    main()