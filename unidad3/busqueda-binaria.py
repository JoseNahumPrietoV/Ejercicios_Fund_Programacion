# Ejercicio 2: Búsqueda Binaria

def busqueda_binaria(arr, objetivo):
    inicio = 0
    fin = len(arr) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2
        if arr[medio] == objetivo:
            return medio
        elif objetivo < arr[medio]:
            fin = medio - 1
        else:
            inicio = medio + 1
    return -1

numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90]

print(busqueda_binaria(numeros, 60))