# Ejercicio 11:
# Escribir un algoritmo que realice la sucesión de Fibonacci.

n = int(input("¿Cuántos términos de la sucesión de Fibonacci deseas mostrar?: "))

a, b = 0, 1

if n <= 0:
    print("Por favor, ingresa un número entero positivo.")
else:
    print("Sucesión de Fibonacci:")
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()
