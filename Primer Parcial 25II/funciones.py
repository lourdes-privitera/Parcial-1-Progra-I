
# 1)

def verificar_entero(cadena: str) -> bool:
    # Verifica que la cadena contenga solo dígitos (0–9)
    # Recibe una cadena como parametro
    # Retorna un Booleano
    if len(cadena) == 0: # Si la cadena está vacía, no es válida
        return False # Retorna False porque la cadena está vacía
    for i in cadena: # Recorre cada carácter de la cadena
        if i < '0' or i > '9': # Si algún carácter no es un dígito (0–9)
            return False # Retorna False porque no es un entero válido
    return True # Si todos los caracteres son dígitos, retorna True

def verificar_decimal(cadena: str) -> bool:
    # Verifica que la cadena contenga solo dígitos y un único punto
    # Recibe una cadena como parametro
    # Retorna un Booleano
    if len(cadena) == 0: # Si la cadena está vacía, no es válida
        return False

    contador_puntos = 0 # Contador para los puntos decimales
    contador_digitos = 0 # Contador para los dígitos numéricos

    for i in cadena: # Recorre cada carácter de la cadena
        if i == '.': # Si encuentra un punto decimal
            contador_puntos += 1 # Suma uno al contador de puntos
            if contador_puntos > 1:  # Si hay más de un punto, no es válido
                return False
        elif '0' <= i <= '9': # Si el carácter es un número entre 0 y 9
            contador_digitos += 1 # Suma uno al contador de dígitos
        else: # Si el carácter no es ni punto ni número
            return False  # si hay algo que no sea número o punto, no es valida
    
    if contador_puntos == 1 and contador_digitos > 0:# Debe tener exactamente 1 punto y al menos un dígito
        return True  # Es un número decimal válido
    else:
        return False # No cumple las condiciones
    
def pedir_indice(tamaño_lista: int) -> int:
    bandera_indice = False # Bandera para controlar la validación
    while bandera_indice == False: # Se repite hasta que el índice sea válido
        indice = input("Ingrese el índice donde va a guardar el dato: ")
        if verificar_entero(indice): # Verifica que sea un número entero válido
            indice_numero = int(indice) # Convierte la cadena a número entero
            if 0 <= indice_numero < tamaño_lista: # Comprueba que esté dentro del rango de la lista
                bandera_indice = True # Si es válido, sale del bucle
            else:
                print("El número debe estar entre 0 y", tamaño_lista - 1)
        else: # Si el caracter no es entero
            print("Entrada inválida. Debes ingresar un número entero.")
    print("Índice seleccionado correctamente.")
    return indice_numero # Devuelve el índice validado

def pedir_numero_decimal() -> float:
    # FUNCIÓN QUE SOLICITA UN NÚMERO DECIMAL VÁLIDO
    bandera_flotante = False # Bandera para controlar la validación
    while bandera_flotante == False: # Se repite hasta que se ingrese un número
        numero_ingresado = input("Ingrese un número decimal: ")

        if verificar_decimal(numero_ingresado):   # Verifica que el número sea decim
            numero_decimal = float(numero_ingresado) # Convierte el texto a número 
            bandera_flotante = True # Marca que la validación fue exitosa
        else:
            print("ERROR: Debe ingresar un número decimal válido.")

    print("Número cargado correctamente.")
    return numero_decimal # Devuelve el número decimal validado

def cargar_aleatoriamente(mi_lista: list, indice: int, numero: float) -> list:
    # Asigna un número en el índice indicado de la lista
    # Recibe una lista donde se cargará un numero decimal en eel indice indicado
    # Retorna: la lista actualizada con el valor asignado
    mi_lista[indice] = numero # Coloca el número dentro de la lista en la posición elegida
    return mi_lista # Devuelve la lista actualizada


# 2) 

def pedir_numero() -> int:
    # FUNCIÓN QUE SOLICITA AL USUARIO UN NÚMERO ENTERO MAYOR O IGUAL A 0
    # No recibe ningún parámetro
    # Retorna un número entero
    bandera_indice = False # Bandera para controlar la validación

    while bandera_indice == False: # Repite mientras el número no sea válido
        entero = input("Ingrese un número entero, mayor o igual a 0: ")

        if verificar_entero(entero):  # Verifica que la entrada contenga solo dígitos
            numero_entero = int(entero) # Convierte la cadena a entero
            if numero_entero >= 0:  # Validamos que sea MAYOR O IGUAL 0
                bandera_indice = True # Cambia la bandera a True, indicando que la entrada es válida
            else:
                print("El número debe ser mayor o igual a 0")
        else:
            print("ERROR: Debes ingresar un número entero mayor o igual a 0")

    return numero_entero 

def calcular_factorial (numero:int) -> int:
    # FUNCIÓN QUE CALCULA EL FACTORIAL DE UN NÚMERO ENTERO DE MANERA RECURSIVA
    # RECIBE: un número entero (numero)
    # RETORNA: el resultado del factorial si el número es positivo, o un mensaje de error si es negativo
    if numero == 0 or numero == 1: #CASO BASE, FIN DE LA RECURSIVIDAD
        resultado = 1 
    else:
        if numero > 0: # Si el número es positivo
            resultado =  numero * calcular_factorial(numero-1) # Llama recursivamente para calcular factorial
        else:
            resultado = "No se puede calcular el factorial" # Caso de error si el número es negativo
            
    return resultado # Devuelve el resultado del factorial o mensaje de error

# 3)
#print(ord("A")) #65
#print(ord("a")) #97
#print(ord("E")) #69
#print(ord("e")) #101
#print(ord("I")) #73
#print(ord("i")) #105
#print(ord("O")) #79
#print(ord("o")) #111
#print(ord("U")) #85
#print(ord("u")) #117

def eliminar_vocales_repetidas_ascii(cadena: str) -> str:  # Define la función que recibe una cadena
    bandera_a = False  # Controla si ya apareció 'a'
    bandera_e = False  # Controla si ya apareció 'e'
    bandera_i = False  # Controla si ya apareció 'i'
    bandera_o = False  # Controla si ya apareció 'o'
    bandera_u = False  # Controla si ya apareció 'u'

    nueva_cadena = ""  # Acumula los caracteres finales sin repetir vocales

    for i in cadena:  # Recorre cada carácter de la cadena original
        codigo = ord(i)  # Obtiene el valor ASCII del carácter

        # Si el carácter es mayúscula (A-Z), la convierte a minúscula sumando 32
        if codigo >= 65 and codigo <= 90:
            codigo_minus = codigo + 32
        else:
            codigo_minus = codigo  # Si ya es minúscula o símbolo, se deja igual

        # Vocales en ASCII: a=97, e=101, i=105, o=111, u=117
        if codigo_minus == 97:  # a
            if bandera_a == False: # Si aún no apareció una 'a'
                nueva_cadena = nueva_cadena + i # Agregamos la 'a' original
                bandera_a = True # Marcamos que ya apareció una 'a'
        elif codigo_minus == 101:  # e
            if bandera_e == False:
                nueva_cadena = nueva_cadena + i
                bandera_e = True
        elif codigo_minus == 105:  # i
            if bandera_i == False:
                nueva_cadena = nueva_cadena + i
                bandera_i = True
        elif codigo_minus == 111:  # o
            if bandera_o == False:
                nueva_cadena = nueva_cadena + i
                bandera_o = True
        elif codigo_minus == 117:  # u
            if bandera_u == False:
                nueva_cadena = nueva_cadena + i
                bandera_u = True
        else:
            nueva_cadena = nueva_cadena + i  # Si no es vocal, se agrega siempre

    return nueva_cadena  # Devuelve la nueva cadena sin vocales repetidas

