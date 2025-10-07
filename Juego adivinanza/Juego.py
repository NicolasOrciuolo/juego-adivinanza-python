import random

numero_secreto = random.randint(1, 101)
intentos = 0
cantidad_max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el número secreto!")

while not adivinado and intentos <= cantidad_max_intentos:
    numero = int(input("Introduce un número del 1 al 100: "))

    if numero == numero_secreto:
        print("Felicitaciones! Has adivinado el número secreto")
        adivinado = True
    elif numero < numero_secreto:
        print("Pista: el número es mayor al adivinado")
    else:
        print("El número es menor al adivinado")

    intentos += 1

if not intentos < cantidad_max_intentos:
    print("¡Game Over! No has podido adivinar dentro de los ",cantidad_max_intentos, " intentos. El número era: ", numero_secreto)