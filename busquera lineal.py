#Ejercicio 1: Busqueda 1 lineal 

# Ejercicio: Búsqueda Binaria

def busqueda_binaria(arreglo, valor_buscado):

    # La búsqueda inicia en la primera posición
    inicio = 0

    # Y termina en la última posición
    fin = len(arreglo) - 1

    # Mientras el rango de búsqueda sea válido
    while inicio <= fin:

        # Calculamos la posición central
        medio = (inicio + fin) // 2

        # Mostramos información para entender el proceso
        print(f"Inicio: {inicio}")
        print(f"Fin: {fin}")
        print(f"Medio: {medio}")
        print(f"Valor central: {arreglo[medio]}")
       # print("-" * 30)

        # Si encontramos el valor
        if arreglo[medio] == valor_buscado:
            return medio

        # Si el valor buscado es menor
        # buscamos únicamente en la mitad izquierda
        elif valor_buscado < arreglo[medio]:
            fin = medio - 1

        # Si el valor buscado es mayor
        # buscamos únicamente en la mitad derecha
        else:
            inicio = medio + 1

    # Si no se encontró el elemento
    return -1


# Arreglo ordenado
numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90]

# Valor a buscar
buscar = 70

# Llamada a la función
resultado = busqueda_binaria(numeros, buscar)

# Mostrar resultado
if resultado != -1:
    print(f"Elemento encontrado en la posición {resultado}")
else:
    print("Elemento no encontrado")