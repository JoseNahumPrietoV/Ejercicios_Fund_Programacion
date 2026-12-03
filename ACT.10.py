numero = int(input("Ingrese un número: "))

factorial = 1

for numero in range(1, numero + 1):
    factorial = factorial * numero

print("El factorial de", numero, "es:", factorial)
