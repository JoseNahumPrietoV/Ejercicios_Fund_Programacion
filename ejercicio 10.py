num = int(input("Ingresa un numero entero positivo: "))

factorial = 1

for i in range(1, num + 1):
    factorial = factorial * i

print("El factorial es:", factorial)