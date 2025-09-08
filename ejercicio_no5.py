import math

class Calculos:
    @staticmethod
    def calcular_suma(suma, x):
        return suma + x

    @staticmethod
    def calcular_x(x, y):
        return x + math.pow(y, 2)

def main():
    suma = float(input('Ingrese un número real para la Suma: '))
    x = float(input('Ingrese un número real para X: '))
    y = float(input('Ingrese un número real para Y: '))

    suma = Calculos.calcular_suma(suma, x)
    x = Calculos.calcular_x(x, y)

    print('El valor dela suma es: ', suma + (x/y))

if __name__ == '__main__':
    main()