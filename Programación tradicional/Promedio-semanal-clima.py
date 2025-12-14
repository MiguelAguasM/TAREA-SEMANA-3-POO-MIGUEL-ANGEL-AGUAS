#Programa que calcular el promedio semanal del clima, utilizando programación tradicional

def ingresar_temperaturas():
    """Solicita al usuario ingresar las temperaturas de los 7 días de la semana.
        Muestra las temperaturas ingresadas."""
    
    temperaturas = []
    print("Calculo de promedio de temperatura semanal")

    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        temperaturas.append(temp)

    return temperaturas


def calcular_promedio(temperaturas):
    """Calcula el promedio de la lista de temperaturas ingredada anteriormente."""
    suma = sum(temperaturas)
    promedio = suma / len(temperaturas)
    return promedio


def main():
    """Función principal para la ejecución del programa."""
    temps = ingresar_temperaturas()
    promedio_semanal = calcular_promedio(temps)

    print("\nResultado")
    print(f"El promedio semanal de temperatura es: {promedio_semanal:.2f} °C")

#Inicio del programa
if __name__ == "__main__":
    main()
