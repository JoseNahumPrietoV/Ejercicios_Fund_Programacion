n = int(input("ingresa un número entero positivo: "))
factorial = 1

for i in range(1, n + 1):
    factorial = factorial * i

print("El factorial es:", factorial)