# Codigo que juega con el usuario piedra, papel y tijera
import random # importación de la librería random

usuario_m = 0 #declaracion de contador de usuario
programa_m = 0 #declaracion de contador programa
empate_m = 0 #declaracion de empates

print("\n----Bienvenido al juego de PIEDRA, PAPEL Y TIJERA----")

while True:
    while True: # validador de entrada para que solo deje pasar las opciondes de piedra, papel o tijera
        usuario = input("\nEscoje entre PIEDRA, PAPEL Y TIJERA: ").upper()
        if usuario == "PIEDRA" or usuario == "PAPEL" or usuario == "TIJERA":
            break
        print("\n!!!Opción no válida!!!")
    
    programa = random.choice(["PIEDRA", "PAPEL", "TIJERA"]) # escoje dentro de una list de forma aleatoria

    print("\nSacaste", usuario, "contra", programa)
    
    if usuario == programa:  
        print("-> EMPATE")
        empate_m += 1
    elif usuario == "PIEDRA" and programa == "PAPEL":  
        print("-> PERDISTE")
        programa_m += 1
    elif usuario == "PAPEL" and programa == "TIJERA":  
        print("-> PERDISTE")
        programa_m += 1
    elif usuario == "TIJERA" and programa == "PIEDRA":  
        print("-> PERDISTE")
        programa_m += 1
    else:  
        print("-> GANASTE")
        usuario_m += 1

    print('\nMARCADOR:')
    print('         Usuario  -> ', usuario_m)
    print('         Programa -> ', programa_m)
    print('         Empate   -> ', empate_m)
    
    x = input('\nPara salir presiona 0: ')
    if x == '0':
        break
    else:
        continue

print('\n--------Gracias por jugar-------\n')