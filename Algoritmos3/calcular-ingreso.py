# Paso 1: Solicitar al usuario que ingrese la edad del cliente
edad = int(input("Por favor, ingrese su edad: "))

# Paso 2: Verificar si la edad ingresada cumple con el requisito para entrar a la discoteca
#if edad >= 18:
#    permitido = True
#else:
#    permitido = False

permitido = True if edad >= 18 else False

# Paso 3: Mostrar al usuario si el cliente puede ingresar o no a la discoteca
if permitido:
    print("Puedes ingresar a la discoteca")
else:
    print("Lo sentimos mucho, no se puede ingresar a la discoteca siendo menor de edad")
