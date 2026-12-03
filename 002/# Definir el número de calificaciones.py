# Definir el número de calificaciones
n = int(input("Ingrese el número de calificaciones: "))

# Definir una variable auxiliar de iteración
i = 1

# Variable para almacenar la suma de las calificaciones
suma = 0

# Pedir cada una de las calificaciones

while i <= n:
    calificacion = int(input(f"Ingrese la calificación {i}: "))
    suma = calificacion + suma
    i = i + 1

# Calcular el promedio
promedio = suma / n

# Imprimir el promedio
print(f"El promedio de las calificaciones es: {promedio}")

# Pedirle al usuario la temperatura y los 7 días de la semana y calcular el promedio de la temperatura semanal
t = float(input("Ingrese la temperatura del primer día: "))
suma_dos = 0
i = 1
while i <= 7:
    temp = float(input(f"Ingrese la temperatura del día {i}: "))
    suma_dos = temp + suma_dos
    i = i + 1
promedio_temp = suma_dos / 7
print(f"El promedio de la temperatura semanal es: {promedio_temp}")