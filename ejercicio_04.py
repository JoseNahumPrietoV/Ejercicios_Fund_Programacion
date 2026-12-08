# Ejercicio 4:
# Requerir al usuario que ingrese un número entero positivo e imprimir todos
# los números correlativos entre el ingresado por el usuario y uno menos del doble del mismo.

n = int(input("Ingresa un número entero positivo: "))

if n > 0:
    for i in range(n, 2 * n):
        print(i)
else:
    print("Por favor, ingresa un número entero positivo.")
