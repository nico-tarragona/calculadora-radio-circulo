# Paso 1: Solicitar al usuario que ingrese el radio del circulo
radio = float(input("Por favor, ingrese el radio del círculo: "))

# Paso 2: Calcular el área del círculo utilizando la fórmula area = π * r^2     
import math
area = math.pi * (radio ** 2)

# Paso 3: Mostrar el resultado
print("El área del círculo con radio", radio, "es: ", area)
