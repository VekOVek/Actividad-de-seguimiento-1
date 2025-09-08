class Calculos:
    @staticmethod
    def calcular_edad_alberto(edad_juan):
        return round(2/3 * edad_juan)
    
    @staticmethod
    def calcular_edad_ana(edad_juan):
        return round(4/3 * edad_juan)

    @staticmethod
    def calcular_edad_mama(edad_juan, edad_alberto, edad_ana):
        return round(edad_juan + edad_alberto + edad_ana)

def main():
    try:
        edad_juan = int(input('Ingrese la edad de Juan: '))
        edad_alberto = Calculos.calcular_edad_alberto(edad_juan)
        edad_ana = Calculos.calcular_edad_ana(edad_juan)
        edad_mama = Calculos.calcular_edad_mama(edad_juan, edad_alberto, edad_ana)

        print('Juan:', edad_juan)
        print('Alberto: ', edad_alberto)
        print('Ana:', edad_ana)
        print('Mamá:', edad_mama)
    except ValueError:
        print('Entrada inválida, ingrese un número entero')

if __name__ == '__main__':
    main()