import math

class Calculos:
    @staticmethod
    def cacular_longitud_circunferencia(radio):
        return 2 * math.pi * radio

    @staticmethod
    def calcular_area_circunferencia(radio):
        return math.pi * math.pow(radio, 2)

def main():
    try:
        radio = float(input('Ingrese el radio de una circunferencia: '))
        print('Longitud Circunferencia:', Calculos.cacular_longitud_circunferencia(radio))
        print('Área Circunferencia:', Calculos.calcular_area_circunferencia(radio))
    except ValueError:
        print('Entrada Inválida, ingrese un número')

if __name__ == '__main__':
    main()