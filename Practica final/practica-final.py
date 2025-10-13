# Paso 1: Definir los valores actuales del tipo de cambio
tipo_cambio_eur_a_mex = 23.70
tipo_cambio_usd_a_mex = 20.75

# Paso 2: Solicitar al usuario el tipo de conversión (EUR a MEX o USD a MEX)
tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ")

# Paso 3: Solicitar al usuario el monto a convertir
monto_a_convertir = float(input("Ingrese el monto a convertir: "))

# Paso 4: Realizar la conversión utilizando el tipo de cambio correspondiente
# Paso 5: Mostrar el resultado de la conversión al usuarios
if (tipo_conversion.upper() == "EUR"):
        resultado = monto_a_convertir * tipo_cambio_eur_a_mex
        print("El resultado de la conversión de EURO a MEXICANO es: ", resultado)
elif (tipo_conversion.upper() == "USD"):
        resultado = monto_a_convertir * tipo_cambio_usd_a_mex
        print("El resultado de la conversión de DOLAR a MEXICANO es: ", resultado)
else:
        print("No está disponible este tipo de conversión actualmente.")
