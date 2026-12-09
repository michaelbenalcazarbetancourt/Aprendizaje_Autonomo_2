# Codigo que juega con el usuario piedra, papel y tijera
import random # importación de la librería random

usuario_m = 0 #declaracion de contador de usuario
programa_m = 0 #declaracion de contador programa
empate_m = 0 #declaracion de empates

opciones = ['PIEDRA', 'PAPEL', 'TIJERA'] # la lista me permite colocar las opciones del juego
reglas = {
    'PIEDRA':'TIJERA',
    'PAPEL':'PIEDRA',
    'TIJERA':'PAPEL'
}#el diccionario me permite colocar las opciones solo de las ganadas

print("\n----Bienvenido al juego de PIEDRA, PAPEL Y TIJERA----")

while True:
    while True:
        usuario = input("\nEscoje entre PIEDRA, PAPEL Y TIJERA: ").upper()
        if usuario in opciones:
            break
        print("\n!!!Opción no válida!!!")
    
    programa = random.choice(opciones)
    print("\nSacaste", usuario, "contra", programa)
    
    if usuario == programa :
        print("-> EMPATE")
        empate_m += 1
    elif reglas[usuario] == programa:
        print("-> GANASTE")
        usuario_m += 1
    else:
        print("-> PERDISTE")
        programa_m += 1

    print('MARCADOR:')
    print('         Usuario  -> ', usuario_m)
    print('         Programa -> ', programa_m)
    print('         Empate   -> ', empate_m)
    x = input('\nPara salir presiona 0: ')
    if x == '0':
        break
    else:
        continue

print('\n--------Gracias por jugar-------\n')