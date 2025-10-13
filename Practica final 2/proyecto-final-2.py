# Paso 1: Solicitar al usuario las medidas de la pieza del mueble en cms
medida_en_cms = float(input("Por favor, ingresar las medidas de la pieza del mueble (en cms): ")) 

# Paso 2: Convertir la medida de cms a pulgadas
medida_en_pulgada = medida_en_cms / 2.54

# Paso 3: Mostrar la medida convertida
print("Las medidas de la pieza ingresada son: ", medida_en_pulgada, "pulgadas.")