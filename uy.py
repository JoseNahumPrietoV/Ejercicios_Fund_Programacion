# Matriz multidimensional (2D: 3 filas x 4 columnas)
cuadricula = [
    [10, 25,  5, 40],
    [15,  8, 30, 12],
    [22,  3, 18, 50]
]

umbral = 20
suma_mayores = 0
coordenadas_encontradas = []


for fila in range(len(cuadricula)):
    for col in range(len(cuadricula[fila])):
        valor = cuadricula[fila][col]
        if valor > umbral:
            suma_mayores += valor
            coordenadas_encontradas.append((fila, col, valor))

print("Suma de valores mayores a", umbral, ":", suma_mayores)
print("Coordenadas (fila, col, valor):", coordenadas_encontradas)