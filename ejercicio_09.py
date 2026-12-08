# Ejercicio 9:
# Escribir un programa que muestre la sumatoria de todos los múltiplos de 3
# encontrados entre el 0 y el 100.

suma = 0
for i in range(0, 101, 3):
    suma += i

print(f"La sumatoria de los múltiplos de 3 entre 0 y 100 es: {suma}")
