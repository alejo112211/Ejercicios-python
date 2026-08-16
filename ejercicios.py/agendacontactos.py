"""
crea una agenda de contactos por terminal.
-Debes implementar funciones de busqueda, insercion, actualizacion y eliminacion de contactos
-Cada contacto debe tener un nombre y un numero de telefono
-El programa debe solicitar en primer lugar cual es la operacion que se quiere realizar y 
    a continuacion los datos necesarios para llevarla a cabo
-El programa no puede dejar introducir numeros de telefono no numericos y que sea de 10 digitos
-Tambien se debe proponer una operacion de finalizacion del programa 

"""
import os 
#SE INICIA EL DICCIONARIO EN VACIO
dict_nombres_telefonos = dict({})
ARCHIVO = "agendacontactos.txt"

#FUNCION PARA CARGAR LOS DATOS DE NOMBRE Y TELEFONO EN ARCHIVO TXT
def cargar_agendacontactos_txt():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as archivo:    #lo lee
            for linea in archivo:
                partes = linea.strip().split(":")   
                if len(partes) == 2:
                    nombre, telefono = partes
                    dict_nombres_telefonos[nombre] = telefono

    return dict_nombres_telefonos

#GUARDA LOS DATOS DE NOMBRE Y TELEFONO EN ARCHIVO TXT = agendacontactos.txt
def guardar_agendacontactos_txt(dict_nombres_telefonos):
    with open(ARCHIVO, "w") as archivo:
        for nombre, telefono in dict_nombres_telefonos.items():
            archivo.write(f"{nombre}:{telefono}\n")
    
#FUNCION PARA INSERTAR UN CONTACTO AL DICCIONARIO (AGENDA)
def insercion(nombreagregar,telefonoagregar):
    if nombreagregar in dict_nombres_telefonos:  #verifica si el nombre ya existe en la agenda. No se pone .values() ya que el nombre es la clave
        print(f"El nombre {nombreagregar} ya existe en la agenda")
    elif telefonoagregar in dict_nombres_telefonos.values():  #verifica si el telefono ya existe en la agenda con .values() ya que el telefono es el valor
        print(f"El telefono {telefonoagregar} ya existe en la agenda ")
    elif telefonoagregar.isdigit() and len(telefonoagregar) == 10:  #verifica si el telefono es numeros e igual a 10
        dict_nombres_telefonos[nombreagregar] = telefonoagregar   #lo agrega al diccionario
        print(dict_nombres_telefonos)         #lo imprime
        print(type(dict_nombres_telefonos))
        guardar_agendacontactos_txt(dict_nombres_telefonos)    #guarda el diccionario en archivo txt
        print("Se agrego el contacto satisfactoriamente!")
    else:
        print("No se pudo agregar el contacto. Compruebelo bien")

#FUNCION PARA ELIMINAR ALGUN CONTACTO
def eliminacion(nombre_eliminar):
    if nombre_eliminar in dict_nombres_telefonos:    #verifica si se encuentra el nombre en el diccionario 
        del dict_nombres_telefonos[nombre_eliminar]   #lo elimina
        guardar_agendacontactos_txt(dict_nombres_telefonos)  #guarda el diccionario en archivo txt
        print(f"se elimino el contacto {nombre_eliminar}")
    else:
        print("No se encontro el nombre del contacto")

#FUNCION PARA ACTUALIZAR EL TELEFONO DE ALGUN CONTACTO
def actualizar(nombreactualizado,telefonoactualizado):
    if nombreactualizado in dict_nombres_telefonos:   #verifica si se encuentra el nombre en el diccionario
        if telefonoactualizado in dict_nombres_telefonos.values(): #verifica si el telefono existe
            print(f"El telefono {telefonoactualizado} ya existe en la agenda")
        elif telefonoactualizado.isdigit() and len(telefonoactualizado) == 10: #verifica si el telefono es numeros e igual a 10
            dict_nombres_telefonos[nombreactualizado] = telefonoactualizado  #actualiza el telefono
            guardar_agendacontactos_txt(dict_nombres_telefonos)             #guarda el diccionario en archivo txt
            print(f"Se actualizo el contacto a {nombreactualizado} y telefono {telefonoactualizado}")
        else:
            print("El telefono debe ser de 10 digitos!")
    else: 
        print(f"No se encontro {nombreactualizado} en la agenda")

#FUNCION PARA BUSCAR UN CONTACTO 
def buscar(nombrebuscado):
    if nombrebuscado in dict_nombres_telefonos: #verifica si el nombre buscado esta en el diccionario
        print("El telefono es: ")
        print(dict_nombres_telefonos[nombrebuscado])
    else: 
        print(f"No se encontro a {nombrebuscado} en la agenda ")


#FUNCION PRINCIPAL
def main():
    dict_nombres_telefonos = cargar_agendacontactos_txt()
    #MENU INTERACTIVO CON WHILE
    while True:
        print("Bienvenido a la agenda de contactos  ")
        print("1. Insertar contacto ")
        print("2. Eliminar contacto ")
        print("3. Ver la lista de contactos  ")
        print("4. Actualizar contacto ")
        print("5. Buscar contacto")
        print("6. Salir de la agenda ")

        opcion = input("Pulse la opcion que desea hacer: ")

        if opcion == "1":
            nombreagregar = input("Ingrese el nombre del contacto: ").strip().lower()  #strip para quitar los espacios y ponerlo todo minuscula1
            telefonoagregar = input("Ingrese el numero de telefono: ").strip()
            llamadoinsercion = insercion(nombreagregar,telefonoagregar)
            print(llamadoinsercion)
        
        elif opcion == "2":
            nombre_eliminar = input("Ingrese el nombre del contacto a eliminar: ").strip().lower()
            nombreparaeliminar = eliminacion(nombre_eliminar) 
            print(nombreparaeliminar)
        
        elif opcion == "3":
            print("Lista de contactos \n")
            print(dict_nombres_telefonos)
            print("\n")

        elif opcion == "4":
            nombreactualizado = input("Ingrese el nombre del contacto: ").strip().lower()
            telefonoactualizado = input("Ingrese el nuevo telefono: ").strip()
            llamadoctualizacion = actualizar(nombreactualizado,telefonoactualizado)
            print(llamadoctualizacion)

        elif opcion == "5":
            nombrebuscado = input("Ingrese el nombre del contacto que desea ver: ").strip().lower()
            llamadobuscar = buscar(nombrebuscado)
            print(llamadobuscar)

        elif opcion == "6":
            print("Saliendo de la agenda. Chao!")
            break
        else: 
            print("Opcion invalida")


main()   #llamar a la funcion principal para ejecutarse 