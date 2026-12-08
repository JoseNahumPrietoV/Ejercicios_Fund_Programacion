# Arreglo bidimensional (3 filas x 3 columnas)
matriz = [
    [10, 20, 30],  # Fila 0
    [40, 50, 60],  # Fila 1
    [70, 80, 90]   # Fila 2
]

print("Elemento en fila 1, columna 2:", matriz[1][2])  # Muestra 60

# Se modifica un dato n
matriz[0][0] = 99  # Cambia el 10 por 99

# 3. Mostrar toda la tabla fila por fila
print("\nContenido completo:")
for fila in matriz:
    print(fila)