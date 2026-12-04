tablero = [
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 0],
    [0, 0, 1, 1, 1],
]
disparos = [(0, 1), (2, 4), (3, 3), (4, 2), (1, 4), (0, 0)]

# Guardar copia del estado inicial (para el bonus y la tarea 5)
inicial = [fila[:] for fila in tablero]

# 1. Mostrar tablero inicial
def mostrar(t, simbolos):
    for fila in t:
        print(" ".join(simbolos[celda] for celda in fila))

print("Tablero inicial:")
mostrar(tablero, {0: "~", 1: "#"})

# 2. Procesar disparos
impactos = 0
fallos = 0
for f, c in disparos:
    if tablero[f][c] == 1:
        tablero[f][c] = 2
        impactos += 1
    elif tablero[f][c] == 0:
        tablero[f][c] = -1
        fallos += 1

# 3. Contadores
print(f"\nImpactos: {impactos} | Fallos: {fallos}")

# 4. Tablero final
print("\nTablero final:")
mostrar(tablero, {0: "~", 1: "#", 2: "X", -1: "o"})

# 5. Filas con barco hundido
print("\nFilas con barco hundido:")
for i in range(len(tablero)):
    tenia_barco = 1 in inicial[i]
    le_quedan = 1 in tablero[i]
    if tenia_barco and not le_quedan:
        print(f"  Fila {i}")

# 6. Bonus: fila con más partes de barco al inicio
mejor_fila = 0
mayor = 0
for i in range(len(inicial)):
    cantidad = sum(inicial[i])
    if cantidad > mayor:
        mayor = cantidad
        mejor_fila = i
print(f"\nFila con más barco: {mejor_fila} ({mayor} partes)")