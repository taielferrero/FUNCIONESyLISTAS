from biblioteca import *


def menu():
    opcion = 0

    while opcion != 9:
        print("1- Importar listas")
        print("2- Usuarios Mexico")
        print("3- Usuarios Brasil")
        print("4- Mas jovenes")
        print("5- Promedio edades")
        print("6- Brasil mayor edad")
        print("7- Mexico/Brasil postal > 8000")
        print("8- Italianos mayores a 40")
        print("9- Salir")

        opcion = int(input("Ingrese opcion: "))

        if opcion == 1:
            importar_listas()
        elif opcion == 2:
            listar_mexico()
        elif opcion == 3:
            listar_brasil()
        elif opcion == 4:
            usuarios_mas_jovenes()
        elif opcion == 5:
            promedio_edades()
        elif opcion == 6:
            brasil_mayor()
        elif opcion == 7:
            mexico_brasil_postal()
        elif opcion == 8:
            italianos_mayores_40()


menu()