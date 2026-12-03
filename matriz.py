# Arreglo multidimensional de 3x3 (3 filas y 3 columnas)
matriz = [
    [10, 20, 30],  # Fila 0
    [40, 50, 60],  # Fila 1
    [70, 80, 90]   # Fila 2
]

# 1. Leer un dato específico: matriz[fila][columna]
print("Dato central:", matriz[1][1])  # Imprime 50

# 2. Modificar un dato
matriz[0][2] = 99  # Cambia el 30 por 99

# 3. Recorrer e imprimir toda la matriz
for fila in matriz:
    print(fila)