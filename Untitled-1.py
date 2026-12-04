# Ejercicio 1: Búsqueda Lineal

def busqueda_lineal(arr, objetivo):
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i
    return -1

numeros = [10, 20, 30, 40, 50,3,4,5,76,87,65,35,1]

resultado = busqueda_lineal(numeros,1)

if resultado != -1:
    print(f"Elemento encontrado en la posición {resultado}")
else:
    print("Elemento no encontrado")