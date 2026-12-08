# Ejercicio 1: Busqueda Lineal

def busquedaLineal(arreglo, objetivo):
    for i in range(len(arreglo)):
        if arreglo[i] == objetivo:
            return i

    return -1 # <-- Variable bandera

numeros = [10, 20, 30, 40, 50, 3, 4, 5, 7, 6, 87, 65, 35, 1]

resultado = busquedaLineal(numeros, 5)

if resultado != -1:
    print(f"Elemento encontrado en la posición {resultado}")
else:
    print("Elemento no encontrado")