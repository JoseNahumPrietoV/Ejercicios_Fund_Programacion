# Pedirle al usuario la temperatura y los 7 días de la semana y calcular el promedio de la temperatura semanal
dias = 1




t = float(input("Ingrese la temperatura del primer día: "))
suma_dos = 0
i = 1
while i <= 7:
    temp = float(input(f"Ingrese la temperatura del día {i}: "))
    suma_dos = temp + suma_dos
    i = i + 1
promedio_temp = suma_dos / 7
print(f"El promedio de la temperatura semanal es: {promedio_temp}")