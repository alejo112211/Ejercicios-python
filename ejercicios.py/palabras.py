"""
Programa que analiza dos palabras diferentes y realiza comprobaciones para descubrir si son:
-Palindromos (se lee igual al derecho y al reves)
-Anagramas (se puede armar otra palabra con las mismas letras)
-Isogramas (una palabra o frase donde cada letra se repite una vez. ej: murcielago , espectaculo, abuelo)
"""

#FUNCION DEL PALINDROMO
def palindromo(palabra1,palabra2):
    palabralimpia1 = palabra1.strip().lower()    #pasa la palabra 1 sin espacios y minuscula
    palabralimpia2 = palabra2.strip().lower()    #pasa la palabra 2 sin espacios y minuscula
    palabralimpia1_lista = list(palabralimpia1)   #pasa la palabra 1 a una lista
    palabralimpia2_lista = list(palabralimpia2)    #pasa la palabra 2 a una lista
    palabralimpia1_alreves = palabralimpia1_lista[::-1]   #invierta la lista = palabra al reves
    palabralimpia2_alreves = palabralimpia2_lista[::-1]

    if palabralimpia1.isalpha():    #si la palabra tiene todo letras sin numeros
        if palabralimpia1_lista == palabralimpia1_alreves:   #si la palabra que esta en la lista es igual a la lista al reves
            print(f"La palabra {palabra1} es palindromo")
        else:
            print(f"La palabra {palabra1} no es palindromo")
    else:
        print(f"{palabra1} no es una palabra")
        
    
    if palabralimpia2.isalpha():
        if palabralimpia2_lista == palabralimpia2_alreves:
            print(f"La palabra {palabra2} es palindromo")         #lo mismo que la anterior funcion
        else:
            print(f"La palabra {palabra2} no es palindromo")
    else:
        print(f"{palabra2} no es una palabra")
        

#FUNCION DEL ANAGRAMA
def anagrama(palabra_anagrama1, palabra_anagrama2):   
    palabralimpia1 = palabra_anagrama1.lower()    #pasa la palabra 1 todo a minuscula
    palabralimpia2 = palabra_anagrama2.lower()    #pasa la palabra 2 todo a minuscula
    palabralimpia1_lista = list(palabralimpia1)   #lo pasa a una lista
    palabralimpia2_lista = list(palabralimpia2)    #lo pasa a una lista


    if not " " in palabralimpia1 and not " " in palabralimpia2:   #si en la palabra 1 y 2 no hay espacios
        if len(palabralimpia1) == len(palabralimpia2):   #si la palabra 1 tiene la misma longitud que la palabra 2
            if palabralimpia1_lista.count(palabralimpia1_lista) == palabralimpia2_lista.count(palabralimpia2_lista):   #si la palabra 1 tiene las mismas letras que la palabra 2
                print(f"La palabra {palabra_anagrama1} es un anagrama de {palabra_anagrama2}")
            else:
                print(f"La palabra {palabra_anagrama1} no es anagrama de {palabra_anagrama2}")
        else:
            print(f"La palabra {palabra_anagrama1} no es anagrama de {palabra_anagrama2}") 
    else:
        print("Ingresaste mas de una palabra. Es solo una palabra bobito")

#FUNCION DEL ISOGRAMA
def isograma(palabra_isograma):
    palabralimpia1 = palabra_isograma.strip().lower()  #pasa la palabra sin espacios y en minusculas
    palabralimpia1_lista = list(palabralimpia1)    #pasa la palabra  a un lista

    for letra1 in palabralimpia1_lista:  # recorre la palabra por cada letra
        if palabralimpia1_lista.count(letra1) > 1:  #si encuentra que la letra se repite mas de una vez devuelve false
            return False
    return True            #si no se repite mas de una vez devuelve true


#FUNCION PRINCIPAL
def main():
    while True:
        print("PALINDROMOS, ANAGRAMAS, ISOGRAMAS")
        print("Analizamos palabras si son palindromos, anagramas o isogramas")
        print("1. Palindromo")
        print("2. Anagrama")
        print("3. Isograma")
        print("4. Salir del programa")

        opcion = input("Ingrese la opcion que desea hacer: ")

        if opcion == "1":
            palabra1 = input("Ingrese la primera palabra: ")
            palabra2 = input("Ingrese la segunda palabra: ")
            palindromo(palabra1, palabra2)
            print("\n")
            
        elif opcion == "2":
            palabra_anagrama1 = input("Ingrese la primera palabra: ")
            palabra_anagrama2 = input("Ingrese la segunda palabra: ")
            anagrama(palabra_anagrama1, palabra_anagrama2)
            print("\n")

        elif opcion == "3":
            palabra_isograma1 = input("Ingrese la primera palabra: ")  
            palabra_isograma2 = input("Ingrese la segunda palabra: ")
            llamadoisograma1 = isograma(palabra_isograma1)
            llamadoisograma2 = isograma(palabra_isograma2)
            print(f"Es {palabra_isograma1} un isograma? = {llamadoisograma1}")
            print(f"Es {palabra_isograma2} un isograma? = {llamadoisograma2}")
            print("\n")

        elif opcion == "4":
            print("Nos vemos. Chao!")
            break
        
        else:
            print("Opcion invalida")
            print("\n")

main()   #llamado a la funcion principal para ejecutarse
 
    



