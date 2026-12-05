# Codigo que juega con el usuario piedra, papel y tijera
print("Bienvenido al juego de PIEDRA, PAPEL Y TIJERA")

while True: # validador de entrada para que solo deje pasar las opciondes de piedra, papel o tijera
    usuario = input("Escoje entre PIEDRA, PAPEL Y TIJERA: ").upper()
    if usuario == "PIEDRA" or usuario == "PAPEL" or usuario == "TIJERA":
        break
    print("Opción no válida")

import random # importación de la librería random

programa = random.choice(["PIEDRA", "PAPEL", "TIJERA"]) # escoje dentro de una list de forma aleatoria

if usuario == programa:
    print("Sacaste", usuario, "contra", programa, ":EMPATE")
elif usuario == "PIEDRA" and programa == "PAPEL":
    print("Sacaste", usuario, "contra", programa, ":PERDISTE")
elif usuario == "PAPEL" and programa == "TIJERA":
    print("Sacaste", usuario, "contra", programa, ":PERDISTE")
elif usuario == "TIJERA" and programa == "PIEDRA":
    print("Sacaste", usuario, "contra", programa, ":PERDISTE")
else:
    print("Sacaste", usuario, "contra", programa, ":GANASTE")
