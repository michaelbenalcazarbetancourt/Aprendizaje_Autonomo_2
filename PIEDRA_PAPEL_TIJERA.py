# Codigo que juega con el usuario piedra, papel y tijera
import random # importación de la librería random
#COLORES
ROJO = "\033[91m"       #PERDISTE
VERDE = "\033[92m"      #Informacion
VERDE_B = "\033[92m"    #VERDE BRILLANTE
AMARILLO = "\033[93m"   #EMPATE
AZUL = "\033[94m"       #MARCADOR
MORADO = "\033[35m"     #MORADO
NEGRILLA= "\033[1m"     #NEGRILLA
END_N = "\033[22m"      #SIN NEGRILLA
ALERTA = "\033[1;97;41m"#ALERTA letra blanca sobre fondo rojo en negrilla
END = "\033[0m"         #RESET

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
    
    print(NEGRILLA+'\n----MENÚ----')
    print(MORADO+'\n1. '+END_N+'Individual')
    print(NEGRILLA+'2. '+END_N+'Parejas')
    print(NEGRILLA+'3. '+END_N+'Individual Extendido LAGARTO - SPOCK')
    print(NEGRILLA+'4. '+END_N+'Parejas Extendido LAGARTO - SPOCK')
    print(NEGRILLA+'5. '+END_N+'Salir'+END)
    
    while True:
        menu = input(VERDE+'\nIngrese una opción: '+END)
        if menu in ('1','2','3','4','5'): # utilizo una tupla para validar
            return menu
        print(ALERTA+'\n!!!Opción no válida!!!'+END)

def ingreso(mensaje,opciones_validas): # ingreso del usuario
    while True:
        usuario = input(AZUL+mensaje+END).upper()
        if usuario in opciones_validas: # para limitar las opciones del usuario
            return usuario
        print(ALERTA+'\n!!!Opción no válida!!!'+END)

def juego(jugador1, jugador2, modo):

    if jugador1 == jugador2:
        print(AMARILLO+NEGRILLA+'-> EMPATE'+END)
        marcador[modo]['Empates'] += 1

    elif jugador2 in reglas[jugador1]: # ingresa al diccionario y compara con la tupla
        print(VERDE_B+NEGRILLA+'-> GANA', jugador1, END)
        marcador[modo]['Jugador 1'] += 1

    else:
        ganador = 'Programa' if modo == 'Individual' else 'Jugador 2'
        print(ROJO+NEGRILLA+'-> GANA', jugador2, END)
        marcador[modo][ganador] += 1

    actualizar_marcador(modo)

def actualizar_marcador (modo): 
    print(NEGRILLA+'\n-----MARCADOR:-----'+END)

    for item, valor in marcador[modo].items():
        print('         '+MORADO+NEGRILLA,item.ljust(10), '->', valor,END) 
 

print(VERDE+NEGRILLA+'\n----Bienvenido al juego de PIEDRA, PAPEL Y TIJERA----'+END)

while menu != '5': # Condicion para salir
    
    menu = menu_f()

    if menu == '1' :
    
        while True:
            usuario = ingreso('Escoje entre PIEDRA, PAPEL Y TIJERA: ',opciones[:3])
            
            programa = random.choice(opciones[:3]) # para limita las opciones del programa

            print('\nSacaste', usuario, 'contra', programa)
            juego(usuario, programa, 'Individual')

            x = input(VERDE+'\nPara regresar al menu presiona 0: '+END)
            if x == '0':
                break
            else:
                continue  
    
    elif menu == '2' :
    
        while True:
            print(NEGRILLA+'\nJUGADOR 1'+END)
            usuario = ingreso('Escoje entre PIEDRA, PAPEL Y TIJERA: ',opciones[:3])
            
            print(NEGRILLA+'\nJUGADOR 2'+END)
            usuario2 = ingreso('Escoje entre PIEDRA, PAPEL Y TIJERA: ',opciones[:3])

            print('\nJugador 1:', usuario, 'contra Jugador 2:', usuario2)
            juego(usuario, usuario2, 'Parejas')
            
            x = input(VERDE+'\nPara regresar al menu presiona 0: '+END)
            if x == '0':
                break
            else:
                continue
    
    elif menu == '3' :

        while True:
            usuario = ingreso('Escoje entre PIEDRA, PAPEL, TIJERA, LAGARTO Y SPOCK: ',opciones)
            
            programa = random.choice(opciones)
            print('\nSacaste', usuario, 'contra', programa)
            juego(usuario, programa, 'Individual')

            x = input(VERDE+'\nPara regresar al menu presiona 0: '+END)
            if x == '0':
                break
            else:
                continue 

    elif menu == '4' :

        while True:
            print(NEGRILLA+'\nJUGADOR 1'+END)
            usuario = ingreso('Escoje entre PIEDRA, PAPEL, TIJERA, LAGARTO Y SPOCK: ',opciones)

            print(NEGRILLA+'\nJUGADOR 2'+END)
            usuario2 = ingreso('Escoje entre PIEDRA, PAPEL, TIJERA, LAGARTO Y SPOCK: ',opciones)

            print('\nJugador 1:', usuario, 'contra Jugador 2:', usuario2)
            juego(usuario, usuario2, 'Parejas')
            
            x = input(VERDE+'\nPara regresar al menu presiona 0: '+END)
            if x == '0':
                break
            else:
                continue

print(VERDE+NEGRILLA+'\n--------Gracias por jugar-------\n'+END)