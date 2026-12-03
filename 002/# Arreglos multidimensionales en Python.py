# Arreglos multidimensionales en Python

nombres = ["Ana", "Luis", "Michelle"]

calificaciones = [
    [8, 9, 10],
    [7, 8, 9],
    [10, 9, 9]
]

for i in range(len(calificaciones)):
    suma = 0

    for calificacion in calificaciones[i]:
        suma += calificacion

    promedio = suma / len(calificaciones[i])

    print("El promedio de", nombres[i], "es", promedio)