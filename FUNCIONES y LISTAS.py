# Ejercicio 1: Desarrollar una función que pida 10 nombres de manera secuencial, los
# guarde en una lista y la retorne. El programa principal debe invocar a la función y
# mostrar por pantalla el retorno

# def pedir_nombres () -> list:
#     lista_nombres = []

#     for i in range(10):
#         datos = input("ingrese 10 nombres: ")
#         lista_nombres.append(datos)

#     return lista_nombres

# resultado = pedir_nombres()
# print(resultado)

# Ejercicio 2: Desarrollar una función que inicialice una lista de 10 números en 0, pida
# posición y número a guardar al usuario, lo guarde en una lista en la posición
# solicitada aleatoriamente y la retorne. El programa principal debe invocar a la
# función y mostrar por pantalla el retorno

# def inicializar_lista () -> list:
#     lista_numeros = [0]*10
#     print(lista_numeros)
#     print("------------------------------")
#     posicion = int(input("ingrese el indice a cambiar: "))
#     numero = int(input("ingrese un numero: "))
#     lista_numeros[posicion] = numero

#     return lista_numeros

# resultado = inicializar_lista()
# print(resultado)

# Ejercicio 3: Desarrollar una función que pida 10 números dentro de un rango
# especificado, validar los números solicitados dentro de ese rango, guardar en una
# lista y retornarla. El programa principal debe invocar a la función y mostrar por
# pantalla el retorno.

# def inicializar_lista () -> list:
#     lista_numeros = []
    
#     while len(lista_numeros) < 10:
#         numero = int(input("ingrese un numero del 1 al 20: "))
#         if numero < 1 or numero > 20:
#             numero = int(input("ERROR. ingrese un numero del 1 al 20: "))
#         lista_numeros.append(numero)

#     return lista_numeros

# resultado = inicializar_lista()
# print(resultado)

# Ejercicio 4: Desarrollar una función que reciba por parámetro, una lista de números
# y un número especificado. La misma debe buscar el número especificado en la lista
# y retornar “True” si existe.

# def encontrar_numero (lista_numeros: list, numero: int) -> bool:
#     for i in range(len(lista_numeros)):
#         if numero == lista_numeros[i]:
#             return True

# lista_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# numero = int(input("ingrese un numero a encontrar: "))
    
# resultado = encontrar_numero(lista_numeros, numero)
# print(resultado)

# Ejercicio 5: Dadas las siguientes listas:
# Nombres=["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Ped
# ro","Antonio", "Eugenia", "Soledad", "Mario", "Mariela"]
# edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]
# Desarrollar una función que reciba por parámetro la lista de edades, busque a las
# personas de menor edad (puede ser más de una) y las retorne. El programa
# principal deberá mostrar nombre y edad de los menores.

# nombres=["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro",
#         "Antonio", "Eugenia", "Soledad", "Mario", "Mariela"]
# edades=[23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]


# def buscar_menores (lista_edades):
#     menor = lista_edades[0]

#     for edad in lista_edades:
#         if edad < menor:
#             menor = edad

#     return menor


# menor_edad = buscar_menores(edades)

# print("Las personas de menor edad son:")

# for i in range(len(edades)):
#     if edades[i] == menor_edad:
#         print(nombres[i], "-", edades[i], "años")

# Ejercicio 6: Analizar los datos del archivo listas_personas.py. Utilizando el archivo
# listas_personas.py. Importar los nombres a una lista. Realizar una función que
# muestre los mismos.

# from listas_personas import nombres


# def mostrar_nombres(lista_nombres):
#     for nombre in lista_nombres:
#         print(nombre)


# mostrar_nombres(nombres)

# Ejercicio 7: Una startup desea analizar las estadísticas de los usuarios de su sitio de
# compras on-line recientemente lanzado al mercado para ello necesita un programa
# que le permita acceder a los datos relevados.
# Realizar una función con el siguiente Menú de Opciones:
# 1-Importar listas
# 2-Listar los datos de los usuarios de México
# 3-Listar los nombre, mail y teléfono de los usuarios de Brasil
# 4-Listar los datos del/los usuario/s más joven/es
# 5-Obtener un promedio de edad de los usuarios
# 6-De los usuarios de Brasil, listar los datos del usuario de mayor edad
# 7-Listar los datos de los usuarios de México y Brasil cuyo código postal
# sea mayor a 8000
# 8-Listar nombre, mail y teléfono de los usuarios italianos mayores a 40
# años
# Ejercicio 8: Crear una función para cada opción de menú.
# Ejercicio 9: Desarrollar las funciones en una biblioteca.

# REALIZADO EN MODULOS
