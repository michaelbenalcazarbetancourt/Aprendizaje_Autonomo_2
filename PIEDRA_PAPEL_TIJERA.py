# Codigo que juega con el usuario piedra, papel y tijera
import random # importación de la librería random

menu = '' # Inicializacion de la variable

opciones = ('PIEDRA', 'PAPEL', 'TIJERA', 'LAGARTO', 'SPOCK') # la tupla me permite colocar las opciones del juego

reglas = { #el diccionario me permite colocar las opciones solo de las ganadas
    'PIEDRA':('TIJERA','LAGARTO'),
    'PAPEL':('PIEDRA','SPOCK'),
    'TIJERA':('PAPEL','LAGARTO'),
    'LAGARTO':('SPOCK','PAPEL'),
    'SPOCK':('PIEDRA','TIJERA')
}

marcador = { #inicializacion de contador de variables
    'Individual': {
        'Jugador 1' : 0,
        'Programa' : 0,
        'Empates' : 0
    },
    'Parejas': {
        'Jugador 1' : 0,
        'Jugador 2': 0,
        'Empates' : 0
    }
}

def menu_f(): # menu
    
    print('\n----MENÚ----')
    print('1. Individual')
    print('2. Parejas')
    print('3. Individual Extendido LAGARTO - SPOCK')
    print('4. Parejas Extendido LAGARTO - SPOCK')
    print('5. Salir')
    
    while True:
        menu = input('Ingrese una opción: ')
        if menu in ('1','2','3','4','5'): # utilizo una tupla para validar
            return menu
        print('\n!!!Opción no válida!!!')

def juego(jugador1, jugador2, modo):

    if jugador1 == jugador2:
        print('-> EMPATE')
        marcador[modo]['Empates'] += 1

    elif jugador2 in reglas[jugador1]: # ingresa al diccionario y compara con la tupla
        print('-> GANA', jugador1)
        marcador[modo]['Jugador 1'] += 1

    else:
        ganador = 'Programa' if modo == 'Individual' else 'Jugador 2'
        print('-> GANA', jugador2)
        marcador[modo][ganador] += 1

    actualizar_marcador(modo)

def actualizar_marcador (modo_de_juego): 
    print('\n-----MARCADOR:-----')
    
    if modo_de_juego == 'Individual':
        print('         Jugador 1 -> ', marcador[modo_de_juego]['Jugador 1'])
        print('         Programa  -> ', marcador[modo_de_juego]['Programa'])
        print('         Empates   -> ', marcador[modo_de_juego]['Empates']) 
    
    elif modo_de_juego == 'Parejas':
        print('         Jugador 1 -> ', marcador[modo_de_juego]['Jugador 1'])
        print('         Jugador 2 -> ', marcador[modo_de_juego]['Jugador 2'])
        print('         Empates   -> ', marcador[modo_de_juego]['Empates']) 

print('\n----Bienvenido al juego de PIEDRA, PAPEL Y TIJERA----')

while menu != '5': # Condicion para salir
    
    menu = menu_f()

    if menu == '1' :
    
        while True:
            while True:
                usuario = input('\nEscoje entre PIEDRA, PAPEL Y TIJERA: ').upper()
                if usuario in opciones[:3]: # para limitar las opciones del usuario
                    break
                print('\n!!!Opción no válida!!!')
            
            programa = random.choice(opciones[:3]) # para limita las opciones del programa

            print('\nSacaste', usuario, 'contra', programa)
            juego(usuario, programa, 'Individual')

            x = input('\nPara regresar al menu presiona 0: ')
            if x == '0':
                break
            else:
                continue  
    
    elif menu == '2' :
    
        while True:
            while True:
                print('\nJUGADOR 1')
                usuario = input('\nEscoje entre PIEDRA, PAPEL Y TIJERA: ').upper()
                if usuario in opciones[:3]:
                    break
                print('\n!!!Opción no válida!!!')
            
            while True:
                print('\nJUGADOR 2')
                usuario2 = input('\nEscoje entre PIEDRA, PAPEL Y TIJERA: ').upper()
                if usuario2 in opciones[:3]:
                    break
                print('\n!!!Opción no válida!!!')

            print('\nJugador 1:', usuario, 'contra Jugador 2:', usuario2)
            juego(usuario, usuario2, 'Parejas')
            
            x = input('\nPara regresar al menu presiona 0: ')
            if x == '0':
                break
            else:
                continue
    
    elif menu == '3' :

        while True:
            while True:
                usuario = input('\nEscoje entre PIEDRA, PAPEL, TIJERA, LAGARTO Y SPOCK: ').upper()
                if usuario in opciones:
                    break
                print('\n!!!Opción no válida!!!')
            
            programa = random.choice(opciones)
            print('\nSacaste', usuario, 'contra', programa)
            juego(usuario, programa, 'Individual')

            x = input('\nPara regresar al menu presiona 0: ')
            if x == '0':
                break
            else:
                continue 

    elif menu == '4' :

        while True:
            while True:
                print('\nJUGADOR 1')
                usuario = input('\nEscoje entre PIEDRA, PAPEL, TIJERA, LAGARTO Y SPOCK: ').upper()
                if usuario in opciones:
                    break
                print('\n!!!Opción no válida!!!')
            
            while True:
                print('\nJUGADOR 2')
                usuario2 = input('\nEscoje entre PIEDRA, PAPEL, TIJERA, LAGARTO Y SPOCK: ').upper()
                if usuario2 in opciones:
                    break
                print('\n!!!Opción no válida!!!')

            print('\nJugador 1:', usuario, 'contra Jugador 2:', usuario2)
            juego(usuario, usuario2, 'Parejas')
            
            x = input('\nPara regresar al menu presiona 0: ')
            if x == '0':
                break
            else:
                continue

print('\n--------Gracias por jugar-------\n')