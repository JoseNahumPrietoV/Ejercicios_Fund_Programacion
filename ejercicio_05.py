# Ejercicio 5:
# Escribir un programa que solicite al usuario una cantidad y luego itere la cantidad
# de veces dada. En cada iteración, solicitar al usuario que ingrese un número.
# Al finalizar, mostrar la suma de todos los números ingresados.

cantidad = int(input("¿Cuántos números deseas ingresar?: "))
suma = 0

for i in range(cantidad):
    numero = float(input(f"Ingresa el número {i + 1}: "))
    suma += numero

print(f"La suma de todos los números ingresados es: {suma}")
