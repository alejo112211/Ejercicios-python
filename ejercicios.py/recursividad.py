#recursividad 

"""
def factorial(n):
    if n < 0:
        return "No ingreses numeros negativos"
    elif n == 0:
        return 1 
    else:
        return n * factorial(n -1)
    

    
print(factorial(-3))
"""

def fibonacci(num):
    if num < 0:
        print("No ingreses numeros negativos")
        return 0
    elif num == 0:
        return 0
    elif num == 1:
        return 1
    else:
        return fibonacci(num - 1) + fibonacci(num - 2)

num = int(input("Ingrese numero para calcular su fibonacci: "))
llamadoFuncion = fibonacci(num)
print(llamadoFuncion)