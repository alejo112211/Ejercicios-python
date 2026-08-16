#calcular si un año es bisiesto o no 
print("Escribe un año  te dire si es bisiesto o no \n")
def bisiesto(año):
    if año%4 == 0:
        if año%100 == 0:
            if año%400 == 0:
                print(f"El año {año} es bisiesto")
            else:
                print(f"El año {año} no es bisiesto")
        else:
            print(f"El año {año} es bisiesto")
    else:
        print(f"El año {año} no es bisiesto")

        
resultado = int(input("Escribe el año: "))
bisiesto(resultado)
