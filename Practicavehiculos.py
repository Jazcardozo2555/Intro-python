"""Guía Práctica: Vectores y Listas en Python"""

"""NIVEL 3 (eje 12) :Búsqueda lineal con bandera: Cargar un vector con N códigos de legajo (sin repetir). Pedir un legajo a buscar y recorrer el vector con un ciclo whi le hasta encontrarlo o llegar al final. 
Informar el índice donde se encuentra o indicar que no existe.""" 
#Problema 12
cantidad_legajos = int(input("Ingrese cantidad de legajos: "))
legajos = []
for pos_actual in range(cantidad_legajos): #Carga sin repetir 
    legajo_ing = input("Ingrese legajo: ")
    while legajo_ing in legajos:
        print("El legajo ya existe")
        legajo_ing = input("Ingrese otro legajo: ")
    legajos.append(legajo_ing) 
legajo_buscar = input("Ingrese el legajo a buscar: ")
pos_actual = 0 #Posicion que vamos a revisar 
legajo_encontrado = False
while pos_actual < len(legajos) and legajo_encontrado == False: #BUSQUEDA dentro del vector 
    if legajos[pos_actual] == legajo_buscar:
        legajo_encontrado = True
    else:
        pos_actual = pos_actual + 1
if legajo_encontrado:
    print("Legajo encontrado en la posicion:", pos_actual)
else:
    print("El legajo no existe") 

""" NIVEL 4 ( eje 16) Ordenamiento por burbuja: Cargar un vector con N apellidos y ordenarlo alfabéticamente de la Z
a la A (orden descendente) utilizando el método de burbuja.""" 
#Problema 16
cantidad_apellidos = int(input("Ingrese cantidad de apellidos: "))
lista_apellidos = []
for posicion_actual in range(cantidad_apellidos):
    apellido_ingresado = input("Ingrese apellido: ")
    lista_apellidos.append(apellido_ingresado)
print("Vector antes de ordenar")
print(lista_apellidos)
for pasada in range(len(lista_apellidos) - 1):
    for posicion_actual in range(len(lista_apellidos) - 1):
        if lista_apellidos[posicion_actual] < lista_apellidos[posicion_actual + 1]:
            apellido_auxiliar = lista_apellidos[posicion_actual]
            lista_apellidos[posicion_actual] = lista_apellidos[posicion_actual + 1]
            lista_apellidos[posicion_actual + 1] = apellido_auxiliar
print("Vector ordenado de Z a A")
print(lista_apellidos)

"""NIVEL 5 (eje 21): Vector plano por bloques (estilo parcial): Cargar un único vector A de manera interactiva
guardando 3 datos consecutivos por cada vehículo: Patente, Marca y Año (índices 0, 1, 2 para el primero; 3, 4, 5 para el segundo, etc.) 
Recorrer el vector con paso 3 (range (0, len (A), 3)) para listar solo los vehículos fabricados a partir del año 2020.""" 
#Problema 21
vehiculos = []
continuar = "S"
while continuar == "S":
    patente_vehiculo = input("Ingrese patente: ")
    marca_vehiculo = input("Ingrese marca: ")
    año_fabricacion = int(input("Ingrese año de fabricacion: "))
    vehiculos.append(patente_vehiculo)
    vehiculos.append(marca_vehiculo)
    vehiculos.append(año_fabricacion)
    continuar = input("Desea ingresar otro vehiculo? (S/N): ")
for posicion_vehiculo in range(0, len(vehiculos), 3): #para mostrar solo los frab. desde 2020 c/d vehiculo ocupa 3 pos
    patente_vehiculo = vehiculos[posicion_vehiculo]
    marca_vehiculo = vehiculos[posicion_vehiculo + 1]
    año_fabricacion = vehiculos[posicion_vehiculo + 2]
    if año_fabricacion >= 2020:
        print(patente_vehiculo)
        print(marca_vehiculo)
        print(año_fabricacion) 

"""NIVEL 5 (eje 22): Integrador de gestión de socios: Cargar de forma interactiva los datos de socios de un club en
vectores paralelos: DNI (sin permitir duplicados), Nombre y Deporte ( "Futbol" , "Basquet" o "Tenis" ), insertándolos ordenados alfabéticamente por Nombre a medida que se cargan. Al finalizar:
Generar un vector Credenciales con el formato "DEPORTE-XXX" , tomando las primeras 3
letras del deporte en mayúscula y los últimos 3 dígitos del DNI.
Informar cuál de los tres deportes tiene mayor cantidad de socios inscriptos.""" 
#Problema 22
dni = []
nom = []
dep = []
seguir = "SI"
while seguir == "SI":
    dni_socio = input("Ingrese DNI: ")
    while dni_socio in dni:
        print("DNI repetido")
        dni_socio = input("Ingrese otro DNI: ")
    nom = input("Ingrese nombre: ")
    dep = input("Ingrese deporte: ")
    pos = 0
    while pos < len(nom) and nom > nom[pos]:
        pos = pos + 1
    dni.insert(pos, dni_socio)
    nom.insert(pos, nom)
    dep.insert(pos, dep)
    seguir = input("Desea seguir? (SI/NO): ") 
    