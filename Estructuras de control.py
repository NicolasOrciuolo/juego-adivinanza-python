# CONDICIONALES TERNARIAS
x = 10

resultado = "positivo" if x>7 else "negativo"

print(resultado)

# BUCLES
#while condicion:

#for indice in range(cantidad):

a = 10
b = 0

try:
    resultado = a/b
    print(int(resultado))
except ZeroDivisionError:
    print("No se puede dividir por cero")
finally:
    resultado = 0
    print("Este mensaje quiero que salga igual a pesar de los errores")