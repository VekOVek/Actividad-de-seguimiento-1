class Calculos:
    @staticmethod
    def calcular_salario_bruto(horas_semana, razon):
        return horas_semana * razon
    
    @staticmethod
    def calcular_retencion_fuente(salario_bruto, retencion):
        return (retencion / 100) * salario_bruto
    
    @staticmethod
    def calcular_salario_neto(salario_bruto, retencion_fuente):
        return salario_bruto - retencion_fuente

def main():
    horas = 48
    razon = 5000
    retencion = 12.5

    salario_bruto = Calculos.calcular_salario_bruto(horas, razon)
    retencion_fuente = Calculos.calcular_retencion_fuente(salario_bruto, retencion)
    salario_neto = Calculos.calcular_salario_neto(salario_bruto, retencion_fuente)

    print('Salario bruto: ', salario_bruto)
    print('Retención en la fuente:', retencion_fuente)
    print('Salario Neto: ', salario_neto)

if __name__ == '__main__':
    main()