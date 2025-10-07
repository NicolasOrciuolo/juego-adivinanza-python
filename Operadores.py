# OPERADORES
# Son símbolos o conjuntos de símbolos que realizan una operación específica en uno o más operandos.

# TIPOS DE OPERADORES:
# Aritméticos
# De comparación
# Lógicos
# De Asignación
# De pertenencia
# De identidad


# OPERADORES ARITMETICOS [+ - * / //(dividir entero) %(resto) **(exponente)]
a = 5
b = 4
c = a + b
print (c)

d = a / b
print(type(d))

e = a // b # // para dividir entero (floor division)
f = a % b # % resto de la división (o módulo, modulus)

print(e)
print(f)

# OPERADORES DE ASIGNACIÓN [= += -= += /= **=]

# OPERADORES DE COMPARACIÓN [== ! != < > <= >=]

# OPERADORES LÓGICOS [and or not]

# OPERADORES DE IDENTIDAD [is is not]
a = 5
b = 5

booleano = a is b

print(booleano)

# OPERADORES DE PERTENENCIA [in not in]

texto = "En este texto pondremos algunas tecnologías: Python, R, Django y TensorFlow"

print("Django" in texto)

print("tensorflow" in texto)