calificaciones = [
    [85, 90, 78],
    [70, 65, 88],
    [95, 92, 100],
    [60, 75, 68],
]
nombres = ["Ana", "Luis", "María", "Carlos"]


print(f"{'Nombre':<10}{'Ex.1':>6}{'Ex.2':>6}{'Ex.3':>6}")
for i in range(len(calificaciones)):
    fila = calificaciones[i]
    print(f"{nombres[i]:<10}{fila[0]:>6}{fila[1]:>6}{fila[2]:>6}")


print("\nPromedio por estudiante:")
promedios_est = []
for i in range(len(calificaciones)):
    prom = sum(calificaciones[i]) / len(calificaciones[i])
    promedios_est.append(prom)
    print(f"  {nombres[i]}: {prom:.2f}")


print("\nPromedio por examen:")
num_examenes = len(calificaciones[0])
for j in range(num_examenes):
    suma = 0
    for i in range(len(calificaciones)):
        suma += calificaciones[i][j]
    print(f"  Examen {j + 1}: {suma / len(calificaciones):.2f}")


maximo = calificaciones[0][0]
pos_i, pos_j = 0, 0
for i in range(len(calificaciones)):
    for j in range(num_examenes):
        if calificaciones[i][j] > maximo:
            maximo = calificaciones[i][j]
            pos_i, pos_j = i, j
print(f"\nCalificación más alta: {maximo} ({nombres[pos_i]}, Examen {pos_j + 1})")


aprobados = sum(1 for p in promedios_est if p >= 70)
print(f"Estudiantes aprobados: {aprobados} de {len(nombres)}")


for i in range(len(calificaciones)):
    calificaciones[i][2] = min(calificaciones[i][2] + 5, 100)
print("\nDespués del bonus:")
for i in range(len(calificaciones)):
    print(f"  {nombres[i]}: {calificaciones[i]}")