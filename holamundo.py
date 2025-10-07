print("Hola mundo!")

#Esto es un texto que será ignorado en la ejecución del programa Python

print("Chau mundo!")

# TIPOS DE DATOS

#----------------
# TEXTO:
#----------------

# - str (cadena de caracteres)
texto = "Cadena de caracteres"

#----------------
# NUMÉRICOS
#----------------

# - int (entero)
numero_entero = 10

# - float (flotante)
numero_flotante = 3.14

# - complex (complejo)
numero_complejo = 2 + 3j

#----------------
# SECUENCIA
#----------------

# - list (lista) [colección ordenada y mutable]
lista = [1,2,3,4]

# - tuple (tupla) [colección ordenada e inmutable]
tupla = (1,2,3)

# - range (rango) [secuencia inmutable de números]
rango = range(0,10)

#----------------
# MAPPING TYPE (MAPEO)
#----------------

# - dict (diccionario) [colección no ordenada de clave-valor]
diccionario = {
    "nombre": "Nico", 
    "edad": 33
    }

#----------------
# SET TYPES (CONJUNTO)
#----------------

# - set (conjunto) [colección no ordenada y mutable de elementos ÚNICOS (no permite repetir)]
conjunto = {1,2,3,4}

# - frozenset (conjunto inmutable) [colección no ordenada e inmutable de elementos ÚNICOS (no permite repetir)]
conjunto_inmutable = frozenset({1,2,3,4})

#----------------
# BOOLEAN TYPES (BOOLEANO)
#----------------

# - boolean [puede ser verdadero o falso]
booleano = True

#----------------
# BINARY TIPES (BINARIO)
#----------------

# - bytes [representa una secuencia inmutable de bytes]
bytes_data = b"datos"

# - bytearray (array de bytes) [representa una secuencia mutable de bytes]
bytearray_data = bytearray(b"datos")

# - memoryview (vista de memoria) [permite acceder a la memoria de objetos de bytes sin hacer una copia]
memoria = memoryview(b"datos")

#----------------
# NONE/NULL (NULO)
#----------------

# - NoneType (nulo) [representa la ausencia de valor o la no definición]
nulo = None






