# Práctica 9: Sumar todos los múltiplos de 3 entre 0 y 100
suma = 0

for i in range(0, 101, 3):
    suma = suma + i

print("La suma de los múltiplos de 3 es:", suma)