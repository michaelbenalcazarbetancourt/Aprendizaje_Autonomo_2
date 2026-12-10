# Codigo que juega con el usuario piedra, papel y tijera
import random # importación de la librería random

menu = '' # Inicializacion de la variable

opciones = ['PIEDRA', 'PAPEL', 'TIJERA'] # la lista me permite colocar las opciones del juego

reglas = { #el diccionario me permite colocar las opciones solo de las ganadas
    'PIEDRA':'TIJERA',
    'PAPEL':'PIEDRA',
    'TIJERA':'PAPEL'
}

marcador = { #inicializacion de contador de variables
    'Jugador 1' : 0,
    'Jugador 2': 0,
    'Programa' : 0,
    'Empates' : 0
}

def menu_f(): # menu
    print('\n----MENÚ----')
    print('1. Individual')
    print('2. Parejas')
    print('3. Salir')
    while True:
        menu = input('Ingrese una opción: ')
        if menu == '1'or menu == '2' or menu == '3':
            return menu
        print('\n!!!Opción no válida!!!')

def juego (jugador1, jugador2, modo): # logica del ganador

    if jugador1 == jugador2 :
        print('-> EMPATE')
        marcador['Empates'] += 1
    
    elif reglas[jugador1] == jugador2:
        print('-> GANA', jugador1)
        marcador['Jugador 1'] += 1
    
    else:
        print('-> GANA', jugador2)
        if modo == 1:
            marcador['Programa'] += 1            
        if modo == 2:
            marcador['Jugador 2'] += 1    
    
    actualizar_marcador(modo)

def actualizar_marcador (modo_de_juego): 
    print('\n-----MARCADOR:-----')
    print('         Jugador 1 -> ', marcador['Jugador 1'])
    
    if modo_de_juego == 1:
        print('         Programa  -> ', marcador['Programa'])
    elif modo_de_juego == 2:
        print('         Jugador 2 -> ', marcador['Jugador 2'])
    
    print('         Empates   -> ', marcador['Empates'])    

print('\n----Bienvenido al juego de PIEDRA, PAPEL Y TIJERA----')

while menu != '3': # Condicion para salir
    menu = menu_f()

    if menu == '1' :
        while True:
            while True:
                usuario = input('\nEscoje entre PIEDRA, PAPEL Y TIJERA: ').upper()
                if usuario in opciones:
                    break
                print('\n!!!Opción no válida!!!')
            
            programa = random.choice(opciones)
            print('\nSacaste', usuario, 'contra', programa)
            juego(usuario, programa, 1)

            x = input('\nPara regresar al menu presiona 0: ')
            if x == '0':
                break
            else:
                continue  
    if menu == '2' :
        while True:
            while True:
                print('\nJUGADOR 1')
                usuario = input('\nEscoje entre PIEDRA, PAPEL Y TIJERA: ').upper()
                if usuario in opciones:
                    break
                print('\n!!!Opción no válida!!!')
            
            while True:
                print('\nJUGADOR 2')
                usuario2 = input('\nEscoje entre PIEDRA, PAPEL Y TIJERA: ').upper()
                if usuario2 in opciones:
                    break
                print('\n!!!Opción no válida!!!')

            print('\nJugador 1:', usuario, 'contra Jugador 2:', usuario2)
            juego(usuario, usuario2, 2)
            
            x = input('\nPara regresar al menu presiona 0: ')
            if x == '0':
                break
            else:
                continue  

print('\n--------Gracias por jugar-------\n')