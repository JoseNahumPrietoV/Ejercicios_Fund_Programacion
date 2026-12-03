# Práctica 5: Solicitar una cantidad de números y mostrar su suma
cantidad = int(input("¿Cuántos números deseas ingresar? "))

suma = 0

for i in range(cantidad):
    numero = int(input("Ingresa un número: "))
    suma = suma + numero

print("La suma total es:", suma)