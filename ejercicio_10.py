# Ejercicio 10:
# Dado un número entero positivo, mostrar su factorial. El factorial de un número
# se obtiene multiplicando todos los números enteros positivos que hay entre el 1 y ese número.

n = int(input("Ingresa un número entero positivo: "))

if n > 0:
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    print(f"El factorial de {n} ({n}!) es: {factorial}")
elif n == 0:
    print("El factorial de 0 (0!) es: 1")
else:
    print("El factorial no está definido para números negativos.")
