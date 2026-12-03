# Práctica 10: Calcular el factorial de un número entero positivo
numero = int(input("Ingresa un número: "))

factorial = 1

for i in range(1, numero + 1):
    factorial = factorial * i

print("El factorial es:", factorial)