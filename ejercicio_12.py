# Ejercicio 12 (Arreglo multidimensional / Matriz):
# Solicitar al usuario las dimensiones (filas y columnas) de una matriz, llenar
# sus elementos por teclado, imprimir la matriz en forma de tabla y calcular:
# - La suma total de todos sus elementos.
# - La suma de cada fila.
# - La suma de la diagonal principal (si la matriz es cuadrada).

filas = int(input("Ingresa el número de filas: "))
columnas = int(input("Ingresa el número de columnas: "))

matriz = []

# Llenado de la matriz (lista de listas)
for i in range(filas):
    fila = []
    for j in range(columnas):
        valor = int(input(f"Elemento [{i}][{j}]: "))
        fila.append(valor)
    matriz.append(fila)

# Imprimir la matriz en formato tabular
print("\nMatriz ingresada:")
for fila in matriz:
    for elemento in fila:
        print(f"{elemento:4}", end=" ")
    print()

# Suma total y suma por cada fila
suma_total = 0
print("\nSuma por fila:")
for i in range(filas):
    suma_fila = sum(matriz[i])
    suma_total += suma_fila
    print(f"Fila {i}: {suma_fila}")

print(f"\nSuma total de todos los elementos: {suma_total}")

# Suma de la diagonal principal (solo si filas == columnas)
if filas == columnas:
    suma_diagonal = sum(matriz[i][i] for i in range(filas))
    print(f"Suma de la diagonal principal: {suma_diagonal}")
