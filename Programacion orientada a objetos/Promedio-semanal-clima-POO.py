# Programa para calcular el promedio semanal del clima utilizando Programación Orientada a Objetos

class ClimaSemanal:
    """Clase para la información del clima de una semana.
        Se aplica encapsulamiento usando atributos privados."""

    def __init__(self):
        # Atributo privado que almacena las temperaturas
        self.__temperaturas = []

    def ingresar_temperaturas(self):
        """Método público para ingresar las temperaturas diarias."""
        print("Calculo de promedio de temperatura semanal")

        for dia in range(1, 8):
            temp = float(input(f"Ingrese la temperatura del día {dia}: "))
            self.__temperaturas.append(temp)

    def calcular_promedio(self):
        """Método que calcula el promedio semanal."""
        return sum(self.__temperaturas) / len(self.__temperaturas)


#Se aplica herencia
class ClimaDetallado(ClimaSemanal):
    """Clase hija que hereda de ClimaSemanal.
        Se reutiliza los métodos sin modificarlos,lo que demuestra el uso de herencia."""

    def mostrar_promedio(self):
        promedio = self.calcular_promedio()
        print("\nResultado")
        print(f"El promedio semanal de temperatura es: {promedio:.2f} °C")


def main():
    """Función principal del programa"""
    clima = ClimaDetallado()
    clima.ingresar_temperaturas()
    clima.mostrar_promedio()


if __name__ == "__main__":
    main()
