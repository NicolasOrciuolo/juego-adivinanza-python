txt = "Seguimos trabajando con Strings"

# Slicing: ponemos desde un índice hasta un índice NO INCLUIDO
print(txt[8:19])

print(txt[:8])

print(txt[-7:])

txt2 = "CUANDO ESCRIBO EN MAYÚSCULA TODOS PIENSAN QUE ESTOY GRITANDO"
minusculas = txt2.lower()
print(minusculas)

txt3 = "este texto es tan importante que si lo pongo en minúscula nadie le presta atención"
mayuscula = txt3.upper()
print(mayuscula)

txt4 = "               Uy! Me dejé algunos espacios antes y después de este texto!              "
textoimportante = "clave "

txtcorregido = txt4.strip() #Strip = Elimina los espacios
txtcorregido2 = textoimportante.strip() #Strip = Elimina los espacios

print(txtcorregido)
print(txtcorregido2)


txt5 = "El contenido de este curso va a durar: {} horas y tendrá {} clases"
horas = 10
clases = 60

print(txt5.format(horas, clases))

txt6 = "El contenido de este curso va a durar: {1} horas y tendrá {0} clases"

print(txt6.format(clases, horas))

# Con la barra \ podemos hacer "escape de caracteres"
txt7 = "La mejor serie que vi en mi vida es \"Breaking Bad\""
print(txt7)





 


