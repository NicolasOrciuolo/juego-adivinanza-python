import math

# Paso 1: Solicitar al usuario que ingrese el área del círculo.
radio = float(input("Por favor, ingrese el radio del círculo: "))

# Paso 2: Calcular el área del círculo utilizando la fórumla AREA = Pi x radio^2
area = math.pi * radio**2

# Paso 3: Mostrar al usuario el resultado del área.
print("El área del círculo con radio ", radio, "es ", area)