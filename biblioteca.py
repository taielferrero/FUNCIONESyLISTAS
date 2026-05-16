from listas_personas import nombres, telefonos, mails, address, postalZip, region, country, edades


def importar_listas():
    return nombres, telefonos, mails, address, postalZip, region, country, edades


def listar_mexico():
    for i in range(len(country)):
        if country[i] == "Mexico":
            print(nombres[i], telefonos[i], mails[i], edades[i])


def listar_brasil():
    for i in range(len(country)):
        if country[i] == "Brazil":
            print(nombres[i], mails[i], telefonos[i])


def usuarios_mas_jovenes():
    menor = edades[0]

    for edad in edades:
        if edad < menor:
            menor = edad

    for i in range(len(edades)):
        if edades[i] == menor:
            print(nombres[i], edades[i], country[i])


def promedio_edades():
    suma = 0

    for edad in edades:
        suma += edad

    print("Promedio:", suma / len(edades))


def brasil_mayor():
    mayor = 0
    posicion = 0

    for i in range(len(country)):
        if country[i] == "Brazil":
            if edades[i] > mayor:
                mayor = edades[i]
                posicion = i

    print(nombres[posicion], edades[posicion])


def mexico_brasil_postal():
    for i in range(len(country)):
        if (country[i] == "Mexico" or country[i] == "Brazil") and postalZip[i] > 8000:
            print(nombres[i], country[i], postalZip[i])


def italianos_mayores_40():
    for i in range(len(country)):
        if country[i] == "Italy" and edades[i] > 40:
            print(nombres[i], mails[i], telefonos[i])