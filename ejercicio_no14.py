class Calculos:
    @staticmethod
    def calcular_cuadrado(numero):
        return numero ** 2
    
    @staticmethod
    def calcular_cubo(numero):
        return numero ** 3

def main():
    try:
        numero = float(input('Ingrese cualquier número real: '))
        print(f'Cuadrado de {numero}:', Calculos.calcular_cuadrado(numero))
        print(f'Cubo de {numero}:', Calculos.calcular_cubo(numero))
    except ValueError:
        print('Entrada inválida, ingrese un número')

if __name__ == '__main__':
    main()