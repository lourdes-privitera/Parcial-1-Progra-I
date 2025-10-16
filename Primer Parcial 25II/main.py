from funciones import * #IMPORTA todo LO QUE TIENE MI MODULO


# 1) 
mi_lista = [None] * 10  # creamos una lista de 10 posiciones

for i in range(len(mi_lista)):
    
    indice = pedir_indice(len(mi_lista))       # pide índice
    numero = pedir_numero_decimal()            # pide número decimal
    mi_lista = cargar_aleatoriamente(mi_lista, indice, numero)  # guarda el valor

print("Lista final cargada:", mi_lista)

# 2) 

pedido = pedir_numero() 

factorial = calcular_factorial(pedido) 

print(f"El factorial de : {pedido} = {factorial}")


# 3) 


texto = "Hola Mariano quiero aprobar"
resultado = eliminar_vocales_repetidas_ascii(texto)
print("Entrada: ", texto)
print("Salida : ", resultado)